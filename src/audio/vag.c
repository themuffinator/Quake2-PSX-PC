#include "vag.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * The SPU's two-tap ADPCM predictor. Coefficients are divided by 64. Index 0 is
 * "no prediction", which is why a silent or freshly-started sample decodes
 * cleanly without special-casing.
 */
static const s32 SPU_F0[5] = { 0, 60, 115,  98, 122 };
static const s32 SPU_F1[5] = { 0,  0, -52, -55, -60 };

void q2_sfx_request_init(q2_sfx_request *r)
{
    memset(r, 0, sizeof(*r));
    q2_sfx_pitch_init(&r->pitch);
    r->volume = r->volume_upper = r->volume_lower = Q2_SFX_VOLUME_DEFAULT;
}

void q2_sfx_request_params(q2_sfx_request *r, s32 pitch, s32 volume, s32 parameter)
{
    q2_sfx_pitch_set(&r->pitch, pitch);
    if (volume != 128) r->volume = (u8)volume;
    if (parameter != -1) r->parameter = (u8)parameter;
}

void q2_sfx_request_begin(q2_sfx_request *r, bool entity_path, int (*next)(void))
{
    if (!entity_path || !next) return;
    if (q2_sfx_pitch_needs_random(&r->pitch, true))
        q2_sfx_pitch_begin(&r->pitch, true, (u32)next());
    if (r->vary_volume && r->volume_upper > r->volume_lower)
        r->volume = (u8)(r->volume_lower +
            (u32)next() % (r->volume_upper - r->volume_lower));
}

/* ------------------------------------------------------------------------- */
/* Sound-request pitch and the SPU rate                                       */
/* ------------------------------------------------------------------------- */
void q2_sfx_pitch_init(q2_sfx_pitch *pitch)
{
    if (!pitch)
        return;

    pitch->current = Q2_SFX_PITCH_DEFAULT;
    pitch->upper   = Q2_SFX_PITCH_DEFAULT;
    pitch->lower   = Q2_SFX_PITCH_DEFAULT;
    pitch->varying = false;
}

void q2_sfx_pitch_set(q2_sfx_pitch *pitch, s32 modifier)
{
    if (pitch && modifier != 0)
        pitch->current = (u8)modifier;
}

void q2_sfx_pitch_add(q2_sfx_pitch *pitch, s32 delta)
{
    if (pitch && delta != 0)
        pitch->current = (u8)((s64)pitch->current + delta);
}

u8 q2_sfx_volume_add(u8 volume, s32 delta)
{
    s32 v;

    if (delta == Q2_SFX_VOLUME_UNCHANGED)
        return volume;

    /* The store is a byte and the test reads it back masked, so the wrap
     * happens BEFORE the clamp. 63 + 40 = 103 fails `sltiu 64` and is pinned;
     * 63 - 40 = 23 passes and is kept. */
    v = (s32)(u8)((s32)volume + delta);
    return (u8)(v < 64 ? v : 63);
}

s32 q2_sfx_voice_volume(u8 volume, s32 scale)
{
    /* `mult` then `sra 4` — an arithmetic shift, not a divide, which for the
     * non-negative products every call site produces is the same thing. */
    return ((s32)volume * scale) >> 4;
}

bool q2_sfx_pitch_set_range(q2_sfx_pitch *pitch,
                            s32 upper_delta, s32 lower_delta)
{
    s64 upper, lower;

    if (!pitch)
        return false;

    upper = (s64)pitch->current + upper_delta;
    lower = (s64)pitch->current + lower_delta;

    /* Retail's callers all produce an ordered byte range. Rejecting a bad
     * reconstruction here avoids both byte wrap and its MIPS divide-by-zero. */
    if (lower < 0 || upper > 255 || upper <= lower)
        return false;

    pitch->upper   = (u8)upper;
    pitch->lower   = (u8)lower;
    pitch->varying = true;
    return true;
}

bool q2_sfx_pitch_needs_random(const q2_sfx_pitch *pitch,
                               bool randomising_path)
{
    return pitch && randomising_path && pitch->varying &&
           pitch->upper > pitch->lower;
}

u8 q2_sfx_pitch_begin(q2_sfx_pitch *pitch, bool randomising_path,
                      u32 random_value)
{
    u32 width;

    if (!pitch)
        return Q2_SFX_PITCH_DEFAULT;

    if (!q2_sfx_pitch_needs_random(pitch, randomising_path))
        return pitch->current;

    width = (u32)pitch->upper - pitch->lower;
    pitch->current = (u8)(pitch->lower + random_value % width);
    return pitch->current;
}

u32 q2_sfx_spu_pitch(u32 sample_rate, u8 modifier)
{
    u64 base;

    /* 0x800724EC performs this first division once, when the VAG is loaded.
     * Keeping the intermediate truncation matters for rates other than the
     * disc's exact 11025/22050 divisors of 44100. */
    base = (u64)sample_rate * Q2_SPU_PITCH_ONE / Q2_SPU_OUTPUT_RATE;
    return (u32)(base * modifier / Q2_SFX_PITCH_UNITY);
}

u32 q2_sfx_step_16_16(u32 sample_rate, u8 modifier, u32 output_rate)
{
    u64 step;

    if (output_rate == 0)
        return 0;

    /* One SPU pitch unit advances the source by 1/4096 sample per 44100 Hz
     * output frame. 65536/4096 reduces to 16 before multiplication. */
    step = (u64)q2_sfx_spu_pitch(sample_rate, modifier) *
           Q2_SPU_OUTPUT_RATE * 16u / output_rate;

    if (step > 0xFFFFFFFFu)
        return 0xFFFFFFFFu;
    return (u32)step;
}

/* ------------------------------------------------------------------------- */
/* Bank loading                                                               */
/* ------------------------------------------------------------------------- */
q2_result q2_sound_bank_load(q2_sound_bank *out, const disc *d, const char *map)
{
    char path[256];
    q2_result r;
    u32 ofs_sound_bank, total_size;
    u32 table0, entries, i;
    const u8 *section;

    if (!out || !d || !map)
        return Q2_ERR_INVALID_ARG;

    memset(out, 0, sizeof(*out));

    snprintf(path, sizeof(path), "Q2DATA/LEVELS/%s/SNDVRAM.DAT", map);

    r = disc_read_file(d, path, &out->buf);
    if (r != Q2_OK)
        return r;

    if (out->buf.size < 12) {
        q2_buf_free(&out->buf);
        return Q2_ERR_BAD_FORMAT;
    }

    /* Three-word header: the VRAM section offset (always 12), the sound bank
     * offset, and the file size as an end sentinel. */
    ofs_sound_bank = q2_rd_u32(out->buf.data + 4);
    total_size     = q2_rd_u32(out->buf.data + 8);

    if (q2_rd_u32(out->buf.data) != 12 ||
        total_size != (u32)out->buf.size ||
        ofs_sound_bank >= total_size) {
        Q2_ERROR("%s: sound bank header failed validation", path);
        q2_buf_free(&out->buf);
        return Q2_ERR_BAD_FORMAT;
    }

    section = out->buf.data + ofs_sound_bank;
    out->section      = section;
    out->section_size = total_size - ofs_sound_bank;

    if (out->section_size < 8) {
        q2_buf_free(&out->buf);
        return Q2_ERR_BAD_FORMAT;
    }

    /* The offset table describes its own length. */
    table0 = q2_rd_u32(section);
    if (table0 < 8 || table0 % 4 != 0 || table0 > out->section_size) {
        Q2_ERROR("%s: sound bank offset table is malformed", path);
        q2_buf_free(&out->buf);
        return Q2_ERR_BAD_FORMAT;
    }

    entries = table0 / 4;
    out->offsets = (u32 *)calloc(entries, sizeof(u32));
    if (!out->offsets) {
        q2_buf_free(&out->buf);
        return Q2_ERR_NO_MEMORY;
    }

    for (i = 0; i < entries; i++)
        out->offsets[i] = q2_rd_u32(section + i * 4);

    /* The last entry is a sentinel equal to the section size. Checking it turns
     * the whole table from plausible into verified for this file. */
    if (out->offsets[entries - 1] != out->section_size) {
        Q2_ERROR("%s: bank sentinel is %u but the section is %u bytes",
                 path, out->offsets[entries - 1], out->section_size);
        free(out->offsets);
        q2_buf_free(&out->buf);
        return Q2_ERR_BAD_FORMAT;
    }

    out->count = entries - 1;

    /*
     * DownloadVAB's placement. It takes min(count, 96) sounds in order and
     * hands each to SfxTransEffect, which asks SpuMalloc (0x8008C80C) for the
     * VAG header's size rounded up to the 8-byte unit (shift 3, mask 7 at
     * 0x800AA4E8/0x800AA4F0). The heap is empty after RemoveVram, so first fit
     * is a running total; a sound that does not fit is skipped and the next
     * is still tried. FRAGTOWE is the one bank on the disc that overflows:
     * 522,000 bytes against 520,176, so its last sound never loads.
     */
    {
        u32 heap = SPU_RAM_SIZE - SPU_RAM_RESERVED;
        u32 slots = out->count < Q2_SFX_BANK_SLOTS ? out->count : Q2_SFX_BANK_SLOTS;
        q2_vag vag;

        for (i = 0; i < slots; i++) {
            u32 need;

            if (!q2_sound_bank_get(out, i, &vag))
                continue;
            need = (vag.data_size + 7u) & ~7u;
            if (need > heap - out->resident_bytes)
                continue;
            out->resident[i] = 1;
            out->resident_bytes += need;
        }
    }
    return Q2_OK;
}

bool q2_sound_bank_resident(const q2_sound_bank *bank, u32 index)
{
    return bank && index < bank->count && index < Q2_SFX_BANK_SLOTS &&
           bank->resident[index];
}

void q2_spu_ram_reset(q2_spu_ram *spu)
{
    if (spu)
        memset(spu, 0, sizeof(*spu));
}

void q2_spu_ram_download(q2_spu_ram *spu, const q2_sound_bank *bank)
{
    u32 i, addr = SPU_RAM_RESERVED;

    if (!spu || !bank)
        return;
    /* First fit on an emptied heap is consecutive: each SpuMalloc splits the
     * front of the one free block, so a sound's address is the heap base plus
     * the rounded sizes of the resident sounds before it. */
    for (i = 0; i < bank->count && i < Q2_SFX_BANK_SLOTS; i++) {
        q2_vag vag;
        u32 need;

        if (!bank->resident[i] || !q2_sound_bank_get(bank, i, &vag))
            continue;
        need = (vag.data_size + 7u) & ~7u;
        if (addr + need > SPU_RAM_SIZE)
            break;
        memcpy(spu->ram + addr, vag.body, vag.data_size);
        spu->slot_addr[i] = addr;
        addr += need;
    }
}

bool q2_spu_ram_voice(const q2_spu_ram *spu, u32 index, const u8 **data, u32 *size)
{
    u32 addr;

    if (!spu || !data || !size || index >= Q2_SFX_BANK_SLOTS)
        return false;
    addr = spu->slot_addr[index];
    if (!addr || addr >= SPU_RAM_SIZE)
        return false;
    *data = spu->ram + addr;
    *size = SPU_RAM_SIZE - addr;
    return true;
}

void q2_sound_bank_free(q2_sound_bank *bank)
{
    if (!bank)
        return;
    free(bank->offsets);
    q2_buf_free(&bank->buf);
    memset(bank, 0, sizeof(*bank));
}

bool q2_sound_bank_get(const q2_sound_bank *bank, u32 index, q2_vag *out)
{
    const u8 *hdr;
    u32 offset;

    if (!bank || !out || !bank->offsets || index >= bank->count)
        return false;

    memset(out, 0, sizeof(*out));

    offset = bank->offsets[index];
    if (!bank->section || offset > bank->section_size ||
        bank->section_size - offset < VAG_HEADER_SIZE)
        return false;

    hdr = bank->section + offset;

    if (memcmp(hdr, "VAGp", 4) != 0)
        return false;

    /* Big endian, uniquely on the disc. */
    out->data_size   = q2_rd_u32be(hdr + 0x0C);
    out->sample_rate = q2_rd_u32be(hdr + 0x10);

    memcpy(out->name, hdr + 0x20, 16);
    out->name[16] = '\0';

    if (out->data_size > bank->section_size - offset - VAG_HEADER_SIZE)
        return false;

    out->body = hdr + VAG_HEADER_SIZE;

    /*
     * Loop detection, done exactly as the engine did it: inspect the flag bytes
     * of body blocks 1 and 2. Deriving it instead from "contains a
     * LoopStart|Repeat block" agrees on all 2,475 samples, but this is the
     * original's own test and costs two byte reads.
     */
    if (out->data_size >= 3 * SPU_BLOCK_SIZE) {
        out->looping = (out->body[17] & SPU_FLAG_REPEAT) &&
                       (out->body[33] & SPU_FLAG_REPEAT);
    }

    return true;
}

u32 q2_sound_bank_total_body(const q2_sound_bank *bank)
{
    u32 total = 0, i;

    if (!bank)
        return 0;

    for (i = 0; i < bank->count; i++) {
        q2_vag vag;
        if (q2_sound_bank_get(bank, i, &vag))
            total += vag.data_size;
    }
    return total;
}

/* ------------------------------------------------------------------------- */
/* SPU-ADPCM                                                                  */
/* ------------------------------------------------------------------------- */
u32 q2_spu_adpcm_validate(const u8 *adpcm, u32 size)
{
    u32 bad = 0, off;

    if (!adpcm)
        return 0;

    for (off = 0; off <= size && size - off >= SPU_BLOCK_SIZE;
         off += SPU_BLOCK_SIZE) {
        u8 shift  = adpcm[off] & 0x0F;
        u8 filter = adpcm[off] >> 4;
        u8 flags  = adpcm[off + 1];

        /* Shift 0 and 1 both occur in real data, so only >12 is invalid. */
        if (shift > 12 || filter > 4 || flags > 7)
            bad++;
    }
    return bad;
}

void q2_spu_voice_start(q2_spu_voice *v, const u8 *adpcm, u32 size)
{
    if (!v)
        return;

    memset(v, 0, sizeof(*v));
    v->adpcm = adpcm;
    v->size  = size;
    v->done  = (adpcm == NULL || size < SPU_BLOCK_SIZE);
}

u32 q2_spu_voice_block(q2_spu_voice *v, s16 *out)
{
    const u8 *adpcm;
    u32 off;
    u8  shift, filter, flags;
    int i;

    if (!v || !out || v->done || !v->adpcm)
        return 0;

    off = v->off;
    if (off > v->size || v->size - off < SPU_BLOCK_SIZE) {
        v->done = true;
        return 0;
    }

    adpcm  = v->adpcm;
    shift  = adpcm[off] & 0x0F;
    filter = adpcm[off] >> 4;
    flags  = adpcm[off + 1];

    if (filter > 4)
        filter = 0;
    /* Reserved shifts retain the host's maximum-attenuation fallback. The
     * hardware edge capture is not yet matched; retail banks use 0..12. */
    if (shift > 12)
        shift = 12;

    for (i = 0; i < SPU_SAMPLES_PER_BLOCK; i++) {
        u8  byte   = adpcm[off + 2 + i / 2];
        s32 nibble = (i & 1) ? (byte >> 4) : (byte & 0x0F);
        s32 sample;

        /* Sign-extend the 4-bit residual into the high bits, then scale. */
        sample = (s32)((u32)nibble << 12);
        sample = (s32)((s16)sample) >> shift;

        /* The two products retain one fractional bit before addition. This
         * differs from both a combined /64 and two independent >>6 taps;
         * the silicon capture vectors in test_spu distinguish all three. */
        sample += (((SPU_F0[filter] * v->prev1) >> 5) +
                   ((SPU_F1[filter] * v->prev2) >> 5)) >> 1;

        if (sample >  32767) sample =  32767;
        if (sample < -32768) sample = -32768;

        out[i] = (s16)sample;

        v->prev2 = v->prev1;
        v->prev1 = sample;
    }

    v->off = off + SPU_BLOCK_SIZE;

    /*
     * The LoopStart flag names where a repeat goes back to. Recorded as it is
     * passed rather than scanned for, which is what the hardware does — the
     * SPU latches the loop address when it decodes the block carrying the bit.
     */
    if (flags & SPU_FLAG_LOOP_START)
        v->loop_off = off;

    /*
     * End marker, AFTER emitting its block. Samples that simply run out without
     * one are handled by the bound above, which is why the 176 terminator-less
     * one-shots do not overrun here.
     *
     * END ALONE STOPS; END|REPEAT LOOPS. This used to stop on End regardless of
     * Repeat, so every looping sample on the disc played exactly once. The
     * predictor history is carried across the jump, as the hardware carries it
     * — resetting it clicks on every repeat.
     */
    if (flags & SPU_FLAG_END) {
        if (flags & SPU_FLAG_REPEAT) {
            v->off    = v->loop_off;
            v->looped = true;
        } else {
            v->done = true;
        }
    }

    return SPU_SAMPLES_PER_BLOCK;
}

u32 q2_spu_adpcm_decode(const u8 *adpcm, u32 size, s16 *out, u32 out_capacity)
{
    q2_spu_voice v;
    s16 block[SPU_SAMPLES_PER_BLOCK];
    u32 written = 0;

    if (!adpcm || !out)
        return 0;

    q2_spu_voice_start(&v, adpcm, size);

    for (;;) {
        u32 n = q2_spu_voice_block(&v, block);
        u32 take;

        if (n == 0)
            break;

        /*
         * ONE PASS. This helper's contract is "decode this sample into a
         * buffer", and a looping voice never reports done — so without this it
         * would fill `out_capacity` with repeats of a two-second ambience. The
         * VOICE path is the one that loops; see q2_spu_voice.looped.
         */
        /* A capacity that ends mid-block keeps the samples that fit, which is
         * what the flat decoder has always done. */
        take = n;
        if (written + take > out_capacity)
            take = out_capacity - written;

        memcpy(out + written, block, take * sizeof(s16));
        written += take;

        /* The block that carries END|REPEAT is still part of the first pass.
         * Stop AFTER copying it, before decoding at the repeat address. */
        if (v.looped || written >= out_capacity)
            break;
    }

    return written;
}
