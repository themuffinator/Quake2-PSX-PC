# Functional parity follow-up

Updated 28 October 2026 against the current checkout and the user's PAL
SLES-01534 disc. This pass checks integration and continuation behavior. It
does not claim whole-game equivalence to a hardware capture.

## Corrected behavior

| Gap | Result |
| --- | --- |
| Creature/player ambient used the same guessed value | Creature bodies now initialize and recover toward native RGB 64; gameplay player bodies use RGB 32. Refresh preserves energy-hit colour, while a fresh player body resets it. |
| Extra players always returned to RIGHT STICK | Each player now owns the controller settings edited through their pause menu. Style selection survives later input frames, respawns and map loads. |
| Inversion, vibration and controller sliders borrowed player one's values | Menu bindings, displayed values, input decoding and motor output use the pausing/playing owner's configuration. Video, sound, crosshair and autocentre remain shared settings. |
| Player one's host mouse suppressed every player's autocentre | Continuous mouse look clears only player one's recenter state. Other players retain the shared retail pad-autocentre setting when their movement runs. |
| Old settings cards could retain another session's new settings | Appended controller fields preserve all existing indices. Missing fields load their defaults; truncated settings payloads are refused before mutation. Saved games and multiplayer settings cards include the new profiles. |
| Returning from multiplayer could retain the previous pauser | The front end selects player one's controller profile on entry. |
| PROCEED skipped retail's player setup | Each player now has an independently controlled NAME / COLOR or TEAM / CONTROLLER panel and a READY state. All active players must be ready, and Team Deathmatch requires both teams. Disconnect/reconnect preserves the panel and cursor. |
| Match startup discarded chosen identities | Names, teams and personal colours survive startup and return to the menu. Bodies, end banners and results use those choices; settings cards save them with the controller profiles. |
| `--movie` returned to QFRONT after completion | Standalone playback exits after the film's authored stop and fade. Campaign and boot films retain their successors. The last film render target remains available for `--shot`. |
| Credits used a guessed HUD-font scroll and looped forever | Read the actual 177-row tables, retain blank spacing, use the menu font and fixed title, clip the roll, and return to Options on Back or completion. Rendering no longer advances time. |
| The campaign outro returned straight to the title | The outro enters credits, then the authored WELL DONE question. Easy/Medium/Hard immediately grant Bronze/Silver/Gold, including when Back skips credits or No declines a save. |
| Unlock tiers never reached persistent settings or saved games | MULTI UNLOCK files share the settings slots and load through MULTIPLAYER → LOAD SETTINGS. Ordinary settings and game saves also retain the tier. Older files remain readable and imply tier NONE. |
| Gold's ALL WEAPONS flag had no grant consumer | Multiplayer start, resume and respawn grant weapons present in the current CastList, fill each player's ammo capacity, retain the held weapon and refresh the carousel. Ordinary frames do not refill ammo. |
| COMMAND's white-key return spawned a fresh zone-4 population | The native key predicate suppresses startup selection. Saves made after collecting the key preserve their already resident creatures and pickups. |
| SECURITY's boss arrival and escape depended on unimplemented frame callbacks | Two completed Tank Commander deaths summon Boss1 and start the four wall timers. The boss's completed death opens the hatch. Pending events and timers survive cold saves. |
| BOSS2 never opened the train after the final fight | The rider's completed death selects Zone4, enables the train door and updates mission text once, including after leaving the arena during its death animation. Jorg's first stage alone cannot open it. |
| POWER2's reactor and laser frame callback never ran | Both pumps start coolant drainage, timed glass destruction and the exit explosion. Early departure completes the reactor; saves preserve an active sequence. The tagged guard shuts off RockLaser, and the two zone-4 banks alternate on their authored clock. |
| POWER1's native explosions and shaft damage never ran | The entrance repeats its two explosions; the shaft follows its sixteen-phase cycle, player-height gate and strict damage box. Cold saves retain its deadline and phase. |
| Acid/lava damage omitted its burn cries | Shared damage admission now queues the victim's sound, with acid protection/throttling and lava's first/fifth/ninth cadence. Retail's `pla_burn2` fallback restores sound in all nineteen PAL banks that carry a burn sample. |
| Zero player damage entered knockback, while negative damage was rejected | Zero skips the impulse block but retains downstream feedback and cheats. Signed damage now follows retail's armour arithmetic, health stores and creature reactions. |
| The event opcode census omitted COMMON scripts | The inspect tool counts both COMMON and ZONE items and lists every FX damage record, so caller claims include both script sources. |
| Every damaging hit assigned an invented weapon flinch | Damage and its feedback now preserve the stored view amplitudes, as retail does. The native reader, pain deadline and separate impact shock remain active. |
| BOSS1's zone-0 laser callback was skipped | The five red entrance lasers follow their authored event states, deal damage once per logic tick and shut down at `DoorBlown`. Cold saves and zone returns retain them; the zone-1 sweep and projection paths stay confined to their branch. |
| BASE3/MAGDEMO's laser wall and shutdown callback were absent | Both zone-3 beams render and damage actors; the contact volume reads the resident zone's operands. The tagged Gunner's completed death disables the wall permanently, including after saves and zone/map returns. |
| Ordinary LASERBEAMs rendered without hurting actors | The shared walk now applies each kind's authored damage and MOD to its first actor, drains creature damage immediately, and respects script shutdown across saves and zone returns. |
| Shared effects ran after the native mission callback | Teleports, laser walls and ordinary lasers now precede that callback, matching retail's random-number and shutdown order. |
| LAB's shared lifts reset during zone changes | Lift A and Lift C retain their position, motion, waiting timer and collision across both seams, cold saves and map returns. A new game clears their history. |
| Loading a mover's saved pose left collision at its starting position | Saved-game apply now rebuilds mover collision before movement and prevents the whole restored offset from becoming a false one-tick push. |
| Five more shared lifts reset at zone seams | SECURITY's two lifts, BOSS1's entrance lift and BOSS2's paired stems now preserve motion and collision through zone changes, cold saves and map returns. |
| SECURITY and BOSS2 omitted their post-boss earthquakes | Both callbacks now apply the native physical impulses, rumble and random explosion sound with their original timing and saved cadence. |
| SECURITY's laser course stayed fully enabled and lacked its moving beams | Its 24 bank/ring/grid gates now follow the native clock and alternating sides; both moving kind-1 beams render and hurt actors on their authored paths. |
| SECURITY's exit lift never latched, and orb arcs vanished on their expiry frame | The lift now holds its upper landing and collision pose through saves and revisits. The orb submits all five arcs after updating every trajectory, preserving expiry damage and native random-number ordering. |
| LAB sweep sparks were absent and BOSS1 sparks used the wrong render area | Both callbacks now use their cached emitter areas. LAB's final signed sweep phase survives saves, and scripted actor use follows both sweeps rather than preceding them or running during a render-only refresh. |
| Restart retained native hazard clocks, while zone gates rearmed actor-use attempts | Full loads now reset module state even within the same map. Ordinary gates retain LAB/BOSS1 use latches and module clocks, subject to each zone callback's explicit resets. Saved games retain their recorded state. |
| Sound effects bypassed native Gaussian filtering and envelopes | Voices now run the SPU predictor, Gaussian filter, pitch accumulator and ADSR at 44,100 Hz, with release tails and immediate logical-slot reuse. Twenty-eight published hardware capture cases match after documented phase alignment. The host output conversion and unmeasured SPU transitions remain open in the audio audit. |
| Music and movies used the wrong CD gain scale | The CD matrix now uses 128 as unity and the mixer applies the native CD-input and main-volume gains. All 512 stereo/volume register combinations are checked against executed PAL SDK code. Independent final-output amplitude and clipping measurements remain open. |
| The mixer downsampled native voices and omitted CD interpolation | Mixing now remains at 44,100 Hz, with native voice consumption and the CD's seven-phase, 25-tap XA interpolation. Movie scheduling/fades use the same output clock. The software reference, full suite and disc sweep pass; independent XA waveform and device-output measurements remain open. |
| RESTART LEVEL reloaded the zone the player died in, with the blaster, and RESUPPLY did the same | Both now restore the copy of save memory taken when the level was last fully loaded. That brings back the arrival zone, position and facing, the carried inventory and every zone's script, population, tallies and mission words. RESUPPLY tops up the restored record as `RestartLevel(1)` does. Settings, cheat level, skill, continues and the random generators carry on (2 November section). |

The controller ownership follows the per-player 34-byte records used by
`0x8001C81C`, the pauser selection at `0x8001C9B4`, and the vibration reader at
`0x8003179C`. Reset at `0x8001BDA8` iterates all four records. Existing
`Q2_SET_*` indices are unchanged; the three additional seven-field profiles
fit the current saved-game and settings-card payloads without a format break.

The host has one keyboard/mouse owner. Extra gamepads expose their own analog
styles and inversion; their unavailable USE MOUSE row is disabled and grey.
They can change their controller profile by pausing and opening PLAYER CONTROL.
These changes do not add multiple host mice or assign physical devices differently.
Before starting a match, PROCEED now opens the shared player-setup screen. The
keyboard and host pointer control player one's panel; each gamepad controls its
assigned panel. The name editor uses directions to select/cycle characters, or
the pointer and wheel on the host. Back leaves a subpanel or cancels READY.

### Player-setup reconstruction

The previous sweep missed this entire reachable screen because its multiplayer
scenarios launched arenas directly. QFRONT `+0x59CC` opens module page 11;
`+0x5D94` dispatches seven per-player states and `+0x75C8` constructs their rows.
`+0x6654` supplies the eight-character alphabet (A–Z, 0–9 and space), while
`+0x6B94` selects four personal colours or two teams. `+0x6F34` allows a ready
player to back out. The all-ready path calls `+0x1F60` to start the match.

QFRONT's two-player builder calls engine `+0x168`, bound at `0x80079C94` to
the **stacked** viewport builder `0x80077900`, with projection 210 and far
distance 4000. Player two's rows move to local x=384 at `+0x9BB8`. Three and
four players use quadrants with projection 160. `+0x9C24` reveals only each
viewport's chosen body. Text, selection bars and models are rendered from the
actual disc assets. These are disassembly-derived layouts; paired hardware
captures have not yet established pixel equivalence.

Settings-card schema 2 appends 24 halfwords for four names, teams and colours.
Its bounded payload capacity is 96 halfwords. Schema-1 cards remain readable
and restore default identities. Truncated records and invalid identity bytes
are rejected before changing live settings. Older executables cannot read the
new schema; settings indices are unchanged. The completion work below adds
reward metadata to container version 2, independently of the opaque schema.

## Rechecked reports

### Credits reconstruction

QFRONT `+0x35C8` installs DEVELOPED BY from `+0xFAF4`; `+0x36A0` streams
the remaining rows from the table at `+0xFB24`, advancing before reading.
The previous string-pool scan missed the opening line, repeated text and
74 blank rows. The generic menu scanner's rejection of empty labels and
single-row tables was mistakenly interpreted as evidence that no tables existed.
The reader now validates raw or relocated records and retains their order.

The native callback uses a sixteen-object ring, inserts every sixteen ticks,
and moves one pixel per tick. The port advances this on the disc's logical
video clock, independent of host rendering. It uses the 16-pixel menu face,
a fixed 32-pixel CREDITS title, the native y=60..203 clip, and QFRONT's subpage
logo state. The normal Back/completion callback is `+0xCCA4`, which opens
Options. The last nonempty row clears at tick 2965; completion follows at 2966.
Esc, Backspace, right-click and controller Back use that return. Confirm and
movement do not dismiss the page.

### Campaign completion and unlock files

The separate campaign continuation is now wired:
the outro enters dispatcher state 17; `0x80018800` calls `0x8007CCE0(1)`,
setting engine `+0x4A8`. QFRONT `+0x3244` then opens credits with a different
return callback, `+0x4454`. Both Back and natural completion reach that callback.
It assigns engine `+0x378` to difficulty + 1 before asking whether to save an
unlock file: Bronze for Easy, Silver for Medium, Gold for Hard. This is a direct
assignment, including after an earlier higher award. No returns to the title
with the award still active; the question has no Back action. Its four static
rows at `+0xF044` and YES/NO at `+0xF0BC` use the 16-pixel face and subpage logo.

YES (`+0xD2C4`) sets bit 31 while clearing the game-save type bits. The native
backend names that file `Q2_MULTI UNLOCK` (`0x80080968` / `0x800AD7D4`), alongside
ordinary `Q2_MULTI DATA`. `0x80080CF0` saves/restores Game Config's engine
`+0x2D0..+0x38B`, which includes the tier. The directory filter at `0x800821DC`
groups both MULTI kinds for LOAD SETTINGS; it does not automatically load the
award at startup. Successful save acknowledgement returns to MULTIPLAYER
(`+0xA244`); cancel returns to the question. Host I/O uses the existing four
settings positions and overwrite/report screens, separately from game slots.

`Q2CF` version 2 adds checksummed tier/type metadata after its opaque payload.
Version 1 remains readable. Invalid tiers, types and unlock-without-tier files
are refused before applying any state. Saved games use an optional `UNLK`
chunk; older games without it restore tier NONE. No installation saves or
settings were migrated or modified during verification.

Reaching Gold exposed a second missing consumer: `Q2_CHEAT_ALL_WEAPONS` was
set but never granted anything. Native `0x8003B040` filters ids 1..11 by the
map's view-model names, ORs their owned bits, fills all six ammo pools to the
current base/bandolier/pack limits, retains the current gun, and writes the
carousel pair. Its callers are variable installation (`0x8001C7BC`, all present
players) and respawn (`0x8003DE38`). The client now performs those event-time
grants, while its ordinary per-frame scalar/settings refresh remains free of
inventory grants. Removing the toggle leaves weapons already granted intact.

The previously recorded three `raster_quads` failures no longer reproduce in
the starting checkout: all 67 baseline CTests passed.

The recorded chaingun cold-reload RNG failure was in its fixture. It advanced
weapon animation without advancing audio, so one-shots never ended. The first
client filled the 24 voices and stopped drawing pitch RNG; the freshly loaded
client could allocate voices and still drew it. The fixture now advances the
production headless mixer every frame and checks that neither timeline drops
voices. All 334 disc-backed save checks pass, including weapon state, ammunition,
projectiles, shot serials and RNG continuation. No gameplay-RNG or voice-allocation
workaround was introduced. Transient sound tails remain outside saved games.

### Native population progression

Reviewing the remaining selector sites exposed three reachable gaps that an
unconditional static name scan could not establish. The census inspected 83
selector calls in 21 campaign/demo LevelBin modules. COMMAND branches on the
white key; SECURITY and BOSS2 call the selector from gameplay callbacks after
specific tagged deaths. The client now implements those decisions and keeps
the existing static scanner as a fallback, with its limitations explicit.

Kill completion follows retail's corpse-detachment/departure calls to
`RegisterKill`, not the first zero-health frame. Stable creature identities
and zone history distinguish a completed casualty from a dormant spawn or
Jorg's living second stage. The optional NMIS v2 chunk adds four SECURITY wall
timers; v1 and saves without NMIS remain readable. Existing pending-event
serialization also preserves an explosion queued just before saving.

The focused selector fixture passes 259 checks. It verifies the real wall and
hatch geometry changes after restoring their pending events, both final-boss
stages, cold saves, map/zone returns and departure while the rider is dying.
COMMAND's white-key fixture changes from four enemies and three pickups to
zero, with the same deterministic camera. SECURITY captures show the arena
before and after Boss1 appears. Disassembly, census, captures and logs are in
`.agents/tmp/functional-parity/selectors/`; detailed retail addresses are in
[ENTITY-AUDIT.md](ENTITY-AUDIT.md).

### Reactor callback follow-up

Tracing actual init registrations found POWER2's missing `+0x11A0` callback.
The core now uses its original red beam faces and spark emitter. Both pumps
start the objective popup and coolant drain; six timed glass breaks stop the
core and emit the native beam/explosion/debris effects; the exit opens at
10000 ticks. Leaving the reactor early completes it for the next visit.
The tagged zone-3 guard's completed death disables RockLaser. Zone 4 alternates
its two laser banks with the original 47-tick dark windows.

NMIS v3 adds the start clock, alarm accumulator and consumed-glass mask while
retaining v1/v2 compatibility. Cold saves preserve the active sequence and
pending event queue. The focused fixture passes 205 checks with real disc
data, disk saves and deterministic engine captures; its unpatched baseline
failed eleven behaviour checks. Evidence, the callback registration census and
before/after images are in `.agents/tmp/functional-parity/callbacks/`.

The image comparison also found that native beams were being queued with a
collision-cell index instead of the drawing-area byte the port expects. The
core and shared LAB/BOSS1/SECURITY helper now resolve that byte, and the fixture
requires actual emitted faces. The corrected core capture differs visibly
from its baseline; a non-empty beam queue alone had missed the defect.

The census also disproved the suggested COMMAND boss-counter gap: its module
installs no frame callback and never consumes the zero-initialized counter.

### POWER1 callback follow-up

POWER1's `+0x5F0` callback and `+0x414` shaft helper are now implemented. The
entrance repeats two explosions after each strict 900-tick deadline. The shaft
advances every 100 ticks through seven blasts and nine silent phases, limiting
itself to the first two blasts when the player is below the shaft. Its strict
damage box uses entity-origin coordinates and sends 30 points through the
ordinary lava damage path. Zone changes reset the deadline while retaining
the phase; map changes clear both; cold saves preserve the exact active state.

NMIS v4 adds these two words and reads versions 1 through 3. The focused fixture
passes 180 checks, with disk save/restore, all cycle phases, damage boundaries,
replay/render exclusion, and an actual headless frame call. Six behaviour
assertions failed on the unpatched baseline. The engine captures show the
restored blast above the shaft's central pedestal. Evidence is under
`.agents/tmp/functional-parity/power1/`.

The entrance coordinates fall outside the retail collision hull. Retail's
unchecked area lookup consequently reads the node-count byte in the chunk
header. The port reproduces that value safely and retains the original spawn,
sound and shock rather than relocating the effects. `MakeBlitzes` has no named
event on the disc, so its kill-counter call is inert. BIGGUN's secondary
callback is its already implemented lightning draw, confirmed against its
eight accumulator updates and by 117 passing disc-backed client checks.

### Shared acid and lava sound path

The missing POWER1 damage cue exposed a shared integration gap. Acid helper
`0x8003DEE4` sounds on each hit admitted by its protection and 400-tick gate.
Lava helper `0x8003DF0C` increments the process-wide word at `0x800AE898` before
testing its low two bits. The executable seeds that word to **3**: calls 1, 5,
9, and so on sound, rather than waiting for the fourth call. Its only located
read/write sites are that helper. The port retains the call count across all
loads and in-session save restoration, with a fresh client starting at zero
calls. Saved games do not rewind it; a paired retail card test remains unmeasured.

Lava requests sound before general invulnerability; acid's suit/invulnerability
tests precede sound. Armour absorption and zero incoming player damage still
reach this stage. The request belongs to the hurt player, and all players share
the lava cadence. A full event queue still consumes the admitted hit. BIGGUN
uses this common hook in place of its old special-case cue, and the client now
drains events after native frame callbacks so POWER1's late cue is not discarded.

The real-disc fixture found a second defect: `Sound_Burn` at `0x8003B7EC` prefers
`pla_burn1` but explicitly falls back to `pla_burn2` at `0x8003B894`. The client
had only named the first. Across all 49 PAL banks, none carries burn1, nineteen
carry burn2, and thirty carry neither. Tests exercise both choices and missing
pairs; no additional replacement is introduced. The production mixer now emits
the selected sample with the existing pitch variation of 33 or 34.

### Signed damage and complete script census

The outer damage routine tests the original amount for zero at `0x80057EC0`
before knockback. Zero player damage still reaches protection, feedback and
the ONE SHOT KILL rewrite, but must leave pending impulse state untouched.
Negative damage enters the native nonzero paths. Both armour helpers reject
zero rather than nonpositive damage, and a negative saved amount restores
inventory. Power armour compares against the signed halfword of twice the
cells; ordinary armour sign-extends its shifted low halfword before the cap.
The full signed remainder passes between stages. The client now also delivers
the creature pain callback for a negative direct-damage reaction, while ordinary
healing outside damage remains free of that callback.

`tests/fixtures/generate_combat_reference.py` runs the actual PAL instructions
at `0x80057A9C` and `0x80057BE4` in a bounded integer interpreter with branch
and load delays. Its sole external hook records `SetWinFade`; it is not a
general PlayStation emulator. The input segment's SHA-256 is pinned to
`2dbdb53efd709a4cb5930ce91a39b55e8edad162c5fb773a7c6fa164a960fda8`.
The generated header contains 130 numeric vectors, with no retail code. They
cover signed damage, positive controls, zero, both skill biases, all armour
classes, energy damage, fade ordering and halfword inventory boundaries.

The caller search also exposed an incomplete inspect-tool census: it counted
ZONE scripts alone. Including COMMON yields 164 Events chunks, 4,179 records
and 6,646 items. All nine FX damage copies are positive: BIGGUN has five copies
of lava damage 1, and WASTE3 has four copies of damage 65. The previously
reported seven copies omitted the two COMMON records. No normal-play negative
damage source has been established; extreme inventory vectors describe defined
arithmetic, not an observed gameplay encounter. These signed-damage edge cases
have no demonstrated ordinary-play pixel change; the weapon correction below
has its own independent capture.

### Damage preserves stored weapon offsets

Following the guessed amplitude writer found another visible discrepancy.
The outer damage routine `0x80057D54` and PlayerThink's feedback block
`0x8003AE10..0x8003AFA8` preserve `client+0x9C/+0x9E`. Spawn initializes the
client with a 224-byte clear at `0x8003B2BC`. The port nevertheless assigned
`damage * 8`, capped to 455, with roll selected from the impact side. That
created an extra weapon flinch. The current client already gives the world
camera plain aim; these offsets feed the gun through `0x8004F404`.

The assignment has been removed. The measured offset reader and serialized
fields remain, including native scaling of explicitly seeded values by the
210-tick pain deadline over a 150-tick period. Impact shock is independent:
the damage routine calls `0x80040800` for its MOD-dependent GameWindow effect.

The reference generator now also executes native damage, the feedback block
with its established register bindings, and view-offset composition. Its 132
cases cover all 22 MOD values, signed/zero damage, both impact sides, armour,
skill, zero amplitudes and seeded amplitudes. The real fade and impact-shock
routines execute; explicit hooks cover memset, axis-vector normalization and
burn/pain audio dispatch. These bounded cases establish the changed paths,
not arbitrary module execution or a whole-console playthrough.

The new simulation checks failed 206 assertions with the guessed assignment
and pass after its removal. A disc-backed fixture waits for the actual pain
deadline, then captures the render target after a 20-point melee hit. Before
the fix its composed offsets were pitch -224 and roll -112; afterward both
are zero, with health still 80 and the damage flash retained. The comparison
changes 10,321 pixels, all in the weapon rectangle (303,140)..(494,247).
Captures are `damage-view-before.png` and `damage-view-after.png` under
`.agents/tmp/functional-parity/damage-audit/`.

### BOSS1 entrance lasers

The callback census exposed a missing branch inside a registered handler.
BOSS1 `+0xD3C` tests the resident zone name and calls `+0x1708` for zone 0.
That branch emits five kind-4 lasers when their named records become disabled,
unless `DoorBlown` is disabled. It bypasses the random sweep velocities,
phase clocks and projection-use callback that belong to zone 1. The client
previously ran only the latter path.

The new disc-backed regression reads the beam order and endpoints directly
from LevelBin and exercises all 32 combinations, damage, the render-only path,
disabled rendering, authored event execution, cold disk saves and zone returns.
It passes 815 checks. A control run with the new dispatch branch removed fails
112 assertions and draws zero beam faces; the corrected capture draws 260.
The matching headless images and disassembly are in
`.agents/tmp/functional-parity/boss1-entrance/`. JAIL5's revisited
`ExplodingBox` / `QuadInCrate` branch remains inert because this disc has no
matching population group. See [the entity audit](ENTITY-AUDIT.md) for offsets
and gate semantics.

### BASE3 / MAGDEMO laser wall

Reviewing the next frame callback found three connected omissions: the shared
LASERWALL renderer/actor sweep, its resident-zone contact-damage binding, and
the native completed-kill shutdown. The wall now emits its two thin red beams,
applies 512 beam damage and 200 contact damage, and stays off after the tagged
Gunner finishes dying. Leaving during its death animation also completes the
kill. Saves retain the state before, during and after death.

The headless fixture uses the actual Scene bounds and scripts on both maps.
Its matching before/after frames change 4,477 pixels and draw 84 beam faces
after the fix. The contact test initially failed six assertions, exposing the
COMMON `-1` object index that had suppressed damage even in resident zone 3.
Details, offsets and MAGDEMO's older import-ABI qualification are recorded in
[the entity audit](ENTITY-AUDIT.md#base3--magdemo-laser-wall).

### Ordinary map lasers and frame order

The shared `DrawLaserBeams` walk at `0x8002EE38` calls the damaging routine
`0x80048DC8`. Passing `ends=0` suppresses endpoint particles, not the actor
sweep at `0x80048F8C` or damage call at `0x80048FB4`. The port had implemented
only the visual half. Crossing a red JAIL2 laser left health at 600; the same
fixed-step capture now shows 88 after one 512-damage hit.

The disc fixture covers all 77 resident beam instances in POWER1, POWER2,
JAIL2, JAIL3, COMMAND and SECURITY. These are 71 authored live beams, six of
which appear in more than one zone; the remaining authored JAIL2 item is
never registered. It checks independent damage/MOD constants, render-only
frames, hidden rendering, exhausted visual pools, disabled records, immediate
creature pain/health persistence, COMMAND's real `LasersOff` switch, a cold
disk save and zone returns. Entering a map without beam records clears the
previous set.

`QuakeLoop` at `0x80038FA4..0x80038FD4` runs teleports, laser walls, ordinary
lasers, then the registered mission callback. The client now uses that order,
including the teleport walk's unconditional 45 random draws. POWER2's zone-4
clock verifies that the bank still draws on its shutdown frame and that the
newly enabled six-beam `Laser1` bank appears on the next frame.

### LAB lift continuity

The next callback review found LAB's `+0x3D0` lift recorder and `+0xD8` entry
restorer had no native implementation. Lift A spans zones 0/3 and Lift C spans
2/4, with different Scene indices on each side. The generic event replay left
both at the bottom on entry. A disc-backed failing control moved each 3600
units upward, crossed the seam, and observed offset zero and idle state.

Both lifts now retain their motion and collision data in unit state. The
entry hook rebinds by name after event replay; neither unloaded zones nor
failed loads erase a previous snapshot. NMIS version 5 adds two bounded
60-byte records to the saved-game payload, retaining readers for versions
1–4. Earlier files cannot recover unloaded lift history they never recorded.
The fixture covers both travel directions, open/wait timers, closing motion,
collision traces and subsequent steps, cold saves with and without a resident
lift, map returns and new-game reset. Native offsets and geometry are recorded
in [the entity audit](ENTITY-AUDIT.md#labs-shared-lift-state).

An older-save case also exposed a shared MOVR restore gap: visible displacement
was applied while collision stayed at its initial pose. Four failing assertions
established the stale bounds and false next-frame push. Saved-game apply now
rebuilds collision immediately, with zero previous motion when an old file did
not record it. V5 LAB records retain their exact previous step.

### SECURITY, BOSS1 and BOSS2 lift continuity

The broader module review found five more lifts with the same omitted
save-memory callbacks: SECURITY's `Lift A`/`Lift B`, BOSS1's `Lift A`, and
BOSS2's `LiftStemA`/`LiftStemB`. All span zones 0 and 1. The failing disc
control moved them partway upward and observed every one reset to idle at
offset zero after crossing the seam. Their state now survives zone and map
departures, saved games and return trips, with collision restored immediately.
BOSS2's paired parts resume together. Separate entries prevent the shared
`Lift A` names from overwriting one another.

NMIS version 6 appends five 60-byte records, keeping versions 1–5 readable.
The combined regression saves all seven native lifts while absent, reopens
the client and checks each map's state. The focused fixture also covers open
wait timers, closing motion, both directions of every seam, collision traces
and next-frame movement, failed loads and new-game reset. Native addresses,
Scene indices and timings are in
[the entity audit](ENTITY-AUDIT.md#security-and-boss-map-lift-continuity).

### SECURITY and BOSS2 earthquakes

The native callback review found two omitted earthquake sequences. The
failing disc control completed both maps' actual boss gates but produced no
player impulses or rumble. SECURITY now shakes from the two Tank Commander
deaths through the fourth wall explosion. BOSS2 begins after the rider's
defeat and its strict 300-tick delay, then follows the native shaking/quiet
cycle. The callbacks restore physical movement, Explosion rumble and the
random positional explosion sound, including the original signed arithmetic.

Three saved clocks preserve pulse cadence through cold loads and zone changes.
NMIS version 7 keeps all earlier readers and leaves an unrecorded legacy BOSS2
clock inactive. Full loads, including Restart/Resupply in the same map, reset
module clocks and SECURITY's pending wall timers, while retaining unit
completion flags. Details and
native addresses are in
[the entity audit](ENTITY-AUDIT.md#security-and-boss2-earthquakes).

### SECURITY laser course

SECURITY's zone-0 callback at `+0xE90` was absent: the failing control found
all 24 patterned lasers enabled and neither moving beam. The restored callback
cycles the six bank positions out and back, the four ring positions and the
two grid positions, alternating sides on the world counter. Its two moving
beams follow a triangular sweep, including their initial vertical section.
Both use the native kind-1 damage and first-hit actor rules.

The static beam walk still precedes the callback, so a changed gate affects
the next frame. Rendering alone does not apply damage or advance either
clock. Existing saved level time, world counter and event flags preserve the
course through cold loads and zone returns without a new save field. Native
addresses, numeric periods and endpoint details are in
[the entity audit](ENTITY-AUDIT.md#security-laser-course).

### SECURITY orb and exit lift

The missing zone-2 callback now holds `HexLift` at its upper landing once
player 0 crosses the native strict height threshold. Its unit-save flag
survives zone changes, map returns and cold saves. Restoring that flag also
restores the raised collision box, while retaining BASE0's different conveyor
collision behavior.

The orb no longer loses its five arcs on their expiry frame. Signed timer
residuals survive saves, and all five trajectories update before any of their
damage calls can consume effect RNG. Both vertical beams and the five arcs
use the fixed orb-origin cell. Rendering alone does not advance trajectories
or deal damage. The existing NMIS layout accommodates both corrections.

PAL's module requests `LiftRing1`, but its zone names contain only `ring`.
The exact lookup is preserved without inventing an asset alias. Native
addresses, the missing-name behavior and compatibility limits are documented
in [the entity audit](ENTITY-AUDIT.md#security-orb-and-exit-lift).

### LAB and BOSS1 endpoint sparks

The port looked up each moving beam endpoint to choose a spark draw area.
LAB's endpoints lie outside PrimaryColl, suppressing both bursts; BOSS1's
endpoints returned area 12 although the native callback submits area 9.
Both now use the areas recorded by their zone-entry callbacks. The original
fifteen-particle velocities, lifetimes, hit rules and dynamic lights remain.

The review also corrected LAB's signed final phase decrement and the order
of both modules' actor-use helpers. Saves retain expiry phases down to -59;
the final beam still damages, later inactive frames stay quiet, and the
normal mission call can rearm the sweep. Actor use follows both sweeps and
is not consumed by rendering alone. Native addresses and the captured failing
controls are in [the entity audit](ENTITY-AUDIT.md#lab-and-boss1-sweep-endpoint-effects).

### Native module lifetimes

The full native loader rereads COMMON and runs LevelBin export 0 even when
Restart or Resupply keeps the current map. Ordinary zone gates retain that
module and run only the indexed zone-entry callback. The port had used the
map name to decide when to reset hazard clocks, but cleared LAB/BOSS1's
one-time actor-use latches at every zone load. Both boundaries are corrected.

The regression exercises six modules, cold saves, failed loads and both real
menu requests. Older hazard fixtures now set the same carry flags as ordinary
zone gates, instead of using full reloads as a substitute. The failing control
left both LAB sweep beams visible after Restart; the corrected frame has none.
Native call paths and module writes are recorded in
[the entity audit](ENTITY-AUDIT.md#module-state-across-gates-and-full-reloads).

## Validation

- The native-lifecycle fixture passes 185 focused checks after its original
  17-failure control. All 5,139 population checks with capture/save output,
  689 save-codec checks, 334 client-save checks and 68 CTests pass. The disc
  sweep passes 215 cases (213 executed, the same two crossing skips).
  Matching LAB Restart frames differ in 32,691 pixels: the stale sweep beams
  and their light are cleared. Native disassembly, before/after PNGs and logs
  are retained in `.agents/tmp/functional-parity/native-lifecycle/`.
  The staged executable and SDL3 match Release, `--version` succeeds, and all
  21 zones across the six affected maps complete 300 headless frames from
  `.install/` without warnings or errors. `stage-verification.json` records
  the hashes and run results.

- The LAB/BOSS1 sweep fixture passes 144 focused checks and the save codec
  passes 689. All 4,652 population checks, 334 client save checks and 68 CTests
  pass. The 215-case disc sweep passes (213 executed, the same two crossing
  skips). Seven-step headless control/corrected captures differ in 859 LAB
  pixels and 10 BOSS1 pixels; the first-frame control reproduces the original
  baseline exactly. Evidence is in `.agents/tmp/functional-parity/native-sweeps/`.
  The staged executable and SDL3 match Release, `--version` succeeds, and all
  five LAB plus both BOSS1 zones complete 300 headless frames from `.install/`
  without warnings or errors. `stage-verification.json` retains the hashes
  and results.

- The SECURITY orb/lift fixture passes 206 focused checks; its failing control
  exposed the missing lift hold and the two-beam expiry frame. The save codec
  passes 687 checks, including the held flag, signed timer bounds and existing
  NMIS compatibility. All 4,530 population checks, 334 client save checks and
  68 CTests pass. The 215-case disc sweep passes (213 executed, two documented
  crossing skips). Matching headless expiry captures differ in 534 pixels:
  the corrected frame keeps all five arcs. Evidence is retained in
  `.agents/tmp/functional-parity/security-orb/`. The staged executable and SDL3
  match Release; `--version` and 300-frame runs in all three SECURITY zones
  pass from `.install/` without warnings or errors. Their results and hashes
  are recorded in `stage-verification.json`.

- The SECURITY laser-course fixture passes 650 focused checks. All 4,350
  population checks, 764 static-laser effect checks and 68 CTests pass. The
  215-case disc sweep passes (213 executed, two documented crossing skips).
  Evidence is in `.agents/tmp/functional-parity/security-lasers/`. Matching
  headless captures at level time 30 and world counter 1 show the changed
  gates and moving beams. The staged executable and SDL3 match Release;
  `--version` and 300-frame runs in all three SECURITY zones pass from
  `.install/` without warnings or errors. `stage-verification.json` retains
  their hashes and results.

- The earthquake fixture passes 184 focused disc checks; the save codec
  passes 685, including NMIS v1–6 compatibility and malformed v7 records.
  All 3,717 population checks, 334 client save checks and 68 CTests pass.
  The 215-case sweep passes (213 executed, the two documented crossing skips).
  Evidence is in `.agents/tmp/functional-parity/earthquakes/`. Matching
  fixed-step SECURITY captures change the player position from
  `(-1849,-11040,-8974)` to `(-2560,-11040,-8642)` with no input; BOSS2 also
  displaces the player. The staged executable and SDL3 match Release, and
  `--version` plus 300-frame smoke runs in all six SECURITY/BOSS2 zones pass
  from `.install/` without warnings or errors. `stage-verification.json`
  records hashes, version and results.

- The SECURITY/BOSS lift fixture passes 771 focused disc checks. The save
  codec passes 661, including v5 compatibility and malformed v6 records.
  The complete population fixture passes 3,557 checks, the client save
  fixture passes 334, and all 68 CTests pass. Baseline failures, native
  disassembly and final logs are in `.agents/tmp/functional-parity/native-lifts/`.
  Matching SECURITY captures differ in 4,908 pixels, confined to the lift at
  the centre of the shaft view. The 215-case disc sweep passes (213 executed;
  PODCITY/THEVAT crossings remain explicit skips). The staged executable and
  SDL3 match the Release build, `--version` starts, and all 13 zones across
  LAB, SECURITY, BOSS1 and BOSS2 complete 300 headless frames from `.install/`
  without warnings or errors. `native-lifts/stage-verification.json` records
  version, hashes and smoke results.

- The LAB lift fixture passes 223 focused disc checks, and the expanded save
  suite passes 609 checks including NMIS v4 compatibility and malformed v5
  records. The full population run passes 2,846 checks and the real-client
  save fixture passes 334. All 68 CTests and the 215-case headless disc sweep
  pass (213 executed, two explicit crossing skips). Matching before/after
  engine captures, disassembly and the failing
  baseline are retained in `.agents/tmp/functional-parity/lab-lifts/`.
  The staged executable and SDL3 match the Release build; `--version` starts
  successfully and all five LAB zones complete 300 headless frames from
  `.install/` without warnings or errors. `lab-lifts/stage-verification.json`
  records version, hashes and results. The matching lift images differ in
  47,251 pixels.

- The ordinary-laser fixture passes 764 checks across six maps. All 2,655
  population checks and 117 generator/evacuation checks pass after the frame
  order change, along with all 68 CTests and the 215-case headless sweep
  (213 executed; PODCITY/THEVAT crossings are explicit skips). Native
  disassembly, the failing baseline, final logs and
  matching JAIL2 before/after captures are under
  `.agents/tmp/functional-parity/static-lasers/`.
  The staged client starts and matches the Release build, including SDL3.
  JAIL2/1, POWER2/4, SECURITY/0, BOSS1/1, LAB/2 and BASE3/3 each complete 300
  fixed-step frames from `.install/` without warnings or errors. Version,
  hashes and smoke results are recorded in `static-lasers/stage-verification.json`.

- The laser-wall follow-up passes 677 focused disc checks, all 2,655 population
  checks and 1,104 effect checks. All 68 CTests and all nine BASE3 headless
  scenarios pass after the Release rebuild. Evidence, exact disassembly and
  before/after/completed engine captures are under
  `.agents/tmp/functional-parity/laserwall/`.
  The staged executable and SDL3 match the Release output; `--version` starts
  successfully. BASE3/3, MAGDEMO/3, BOSS1/0 and LAB/2 each complete 300 fixed-step
  headless frames from `.install/` without warnings/errors. Hashes and results
  are recorded in `laserwall/stage-verification.json`.

- The BOSS1 entrance follow-up passes 815 focused checks and all 2,027
  population checks. All 68 CTests, six BOSS1 headless scenarios and nine LAB
  scenarios pass after the complete Release rebuild. These cover map startup,
  event scripts, gates, crossings and save/load; they are not full playthroughs.
  Matching doorway captures differ in 2,720 pixels within (216,82)..(329,172).
  Evidence is retained under `.agents/tmp/functional-parity/boss1-entrance/`.
  The staged executable and SDL3 hashes match the Release output. BOSS1 zones
  0 and 1, LAB zone 2 and BASE1 zone 0 each complete 300 headless frames from
  `.install/` without warnings/errors; `stage-verification.json` records them.
- The weapon-offset follow-up passes 1,120 simulation checks and all nine
  focused disc-client checks. `view-baseline.log` and `view-before.log` retain
  the failing controls; `sim.log` and `view-after.log` record the corrections.
  After the complete Release rebuild, all 68 CTests and all 215 headless sweep
  cases pass again (213 executed, two explicit no-gate skips).
- The signed-damage follow-up passes 695 combat checks, including the 130 native
  vectors; its initial regression run failed 145 checks. All 45 synthetic
  creature-client checks and 10,536 disc-audio checks pass. All 68 CTests and
  the complete 215-case headless sweep pass again (213 executed, two explicit
  no-gate skips). Evidence, the native segment used to regenerate the numeric
  fixtures, disassembly and the complete script census are retained under
  `.agents/tmp/functional-parity/damage-audit/`.
- The burn-sound follow-up passes 724 simulation checks, 10,536 disc-audio
  checks, 1,240 population checks and 117 BIGGUN client checks. All 68 CTests
  and the full 215-case headless sweep pass again. The focused POWER1 fixture
  also checks mixer output, victim ownership, persistent cadence and the late
  native callback. Evidence and the actual mixed WAV are in
  `.agents/tmp/functional-parity/burn-sounds/`. The current staged executable
  and SDL3 hashes match the Release output. POWER1/1, BIGGUN/1, BOSS1/0 and
  BASE1/0 each completed 300 headless frames from `.install/` with zero
  warnings/errors; `stage-verification.json` records version and hashes.
- All 68 configured CTests pass in a complete Release run after the POWER1
  follow-up. The credits test adds 747 checks for table bounds, malformed pointers,
  blank/repeated rows, ring wrap, host-rate-independent timing, completion and
  native/adaptive draw-area clipping. The prior CRT legacy-card correction and
  full-capacity settings-container round trip also pass. The save unit suite
  now passes 592 checks, including legacy NMIS v1/v2/v3, wall/reactor/shaft clocks, malformed native
  state, legacy containers and malformed rewards.
- After the POWER1 follow-up, the full 215-case headless disc sweep passed:
  213 cases executed and two gate cases were explicitly skipped because
  PODCITY and THEVAT have no inter-zone gate. It covers loading, rendering,
  scripts, combat, saves, campaign transitions and cinematic starts.
- Both credits scenarios and the new 5,000-frame campaign completion pass.
  Standalone intro and outro playback finish without entering credits or
  awarding a tier. A separate 300-frame BASE1 smoke
  run from `.install/` has no warnings or errors. The staged executable and
  SDL3 hashes match the Release build; `--version` reports
  `v0.2.0-20-ga590ce9-dirty`.
- The added standalone-movie completion regression passes. The PAL intro shows
  all 1,280 intended pictures and exits after 1,539 fixed-step frames, before the
  5,000-frame diagnostic cap, with no errors or warnings.
- All 18 split-screen scenarios pass: thirteen arenas and full two/four-player
  Deathmatch, Team Deathmatch and Versus lifecycle checks, including READY and
  return to the multiplayer menu.
- The disc-backed controller capture fixture passes 84 checks. Its images come
  from the engine framebuffer with fixed headless stepping; they show each
  player's own style, inversion, vibration and slider values.
- The disc-backed save fixture passes 334 checks. Menu and split-client tests
  additionally cover profile isolation, actual inverted input, motor ownership,
  current/legacy settings round trips and malformed-card refusal.
- The full disc-backed population fixture passes 1240 checks without capture
  output; the focused selector run passes 259 with on-disk save round trips
  and engine captures. Both run headlessly, and save tests use project-local
  TEMP/TMP/TMPDIR. Current full-suite logs are under `power1/`; the prior
  selector pass's captures and logs remain under `selectors/`.
  The selector pass staged BASE1 zone 0, SECURITY zone 1 and BOSS2 zone 1; each
  complete 300 headless frames from `.install/` without warnings or errors.
  The reactor pass additionally checks POWER2 zones 0/3/4, LAB zone 2 and
  BASE1 zone 0 for 300 headless frames each from the refreshed `.install/`.
  The POWER1 pass checks its zones 0/1/2, POWER2 zone 0, BIGGUN zone 1 and
  BASE1 zone 0 for 300 headless frames each, again without warnings or errors.
  `--version` starts successfully; executable and SDL3 hashes match Release.
- The player-setup fixture passes 1,220 checks. It enters through PROCEED with SDL-local virtual pads,
  edits all four names and teams, changes independent controller styles, checks
  rapid Start/Back aliases, waits for every READY, starts Team Deathmatch and
  reaches its results screen. It also starts two-player Deathmatch and
  three-player Versus. Two-player setup keeps its retail stacked layout even
  when the ensuing match uses the user's vertical split preference.
- Menu checks cover held entry input, name alphabet/length, colour/team wrap,
  disconnected-player restoration, the two-team gate, readiness and mouse hit
  areas. Synthetic controller events and coordinate-level pointer tests do not
  read or control the user's input devices.
- The credits client fixture passes 274 checks against the real PAL disc,
  compares raw and relocated row decoding, checks the exact completion tick,
  rejects Confirm, and handles held/tapped controller Back. Repeated draws and
  window-aspect changes leave the timeline unchanged. Engine captures show the
  opening rows, later groups, a wide display and the returned Options page.
- The unlock client fixture passes 332 checks: actual relocated page records,
  all three awards, natural/Back completion, No, cancel/retry, overwrite
  refusal, failed I/O, fresh-client settings loads, and ordinary settings
  retaining the tier. It starts a four-player match from the restored Gold
  page and checks grants, all ammo capacities, respawn and non-refilling
  frames. BASE1 verifies that missing weapon models are not granted.

Reproduction from the repository root:

```powershell
ctest --test-dir build-msvc -C Release --output-on-failure --parallel 4
python tests/check_headless_disc.py --disc .install/disc/game.cue --output .agents/tmp/functional-parity/disc-sweep --jobs 4
python tests/check_split_support.py --client .install/q2psx.exe --disc .install/disc/game.cue --output .agents/tmp/functional-parity/multiplayer
```

The save/capture fixtures require existing output directories:

```powershell
.\build-msvc\bin\Release\test_client_save.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/save-verified
.\build-msvc\bin\Release\test_client_menu.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/controllers --profiles
.\build-msvc\bin\Release\test_client_menu.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/players --players
.\build-msvc\bin\Release\test_client_menu.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/credits --credits
.\build-msvc\bin\Release\test_client_menu.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/unlocks --unlocks
.\build-msvc\bin\Release\test_client_menu.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/reinsert --reinsert
.\build-msvc\bin\Release\test_client_population.exe --disc .install/disc/game.cue
.\build-msvc\bin\Release\test_client_population.exe --selectors .install/disc/game.cue .agents/tmp/functional-parity/selectors/after
.\build-msvc\bin\Release\test_client_population.exe --callbacks .install/disc/game.cue .agents/tmp/functional-parity/callbacks
.\build-msvc\bin\Release\test_client_population.exe --power1 .install/disc/game.cue .agents/tmp/functional-parity/power1
.\build-msvc\bin\Release\test_client_population.exe --boss1 .install/disc/game.cue .agents/tmp/functional-parity/boss1-entrance/after
.\build-msvc\bin\Release\test_client_population.exe --nativelifts .install/disc/game.cue .agents/tmp/functional-parity/native-lifts
.\build-msvc\bin\Release\test_client_population.exe --quakes .install/disc/game.cue .agents/tmp/functional-parity/earthquakes
.\build-msvc\bin\Release\test_client_population.exe --security-lasers .install/disc/game.cue .agents/tmp/functional-parity/security-lasers
.\build-msvc\bin\Release\test_client_population.exe --security-orb .install/disc/game.cue .agents/tmp/functional-parity/security-orb
.\build-msvc\bin\Release\test_client_population.exe --native-sweeps .install/disc/game.cue .agents/tmp/functional-parity/native-sweeps
.\build-msvc\bin\Release\test_client_effects.exe --headless .install/disc/game.cue .agents/tmp/functional-parity/damage-audit/view-after --hurt
```

Evidence is retained under `.agents/tmp/functional-parity/`. No disc data or
external implementation code is added to the repository.

## Actor ambient lighting

Native allocation at PAL `0x8006C098` seeds current ambient (`+0x2AC`) and
target ambient (`+0x2B0`) to RGB 64. Gameplay player spawn at `0x8003B250`
explicitly replaces both with RGB 32 at `0x8003B444..0x8003B470`. The port had
retained a guessed 48 for both actor types; its initially zeroed player record
could also start with zero ambient until the presentation pass raised it.

The independent fixture executes both verified retail executables: 50 player
spawn prefixes, 1,024 complete fade calls, and export-2 initialization followed
by shared spawning/export 0 for all 49 distinct creature module images (24 PAL,
25 US, representing 166 module occurrences per disc). Those creature spawns
retain RGB 64 without writing either colour. Geometry, model lookup and sound
services use explicit recorded hooks and neutral records; the native link and
monster-start functions execute. These are bounded initialization/fade tests,
not full-machine or paired retail-frame evidence.

The actor refresh now distinguishes first player conversion from a later
refresh. Four-player tests retain hit colour through refresh, compare 32
recovery ticks against native results, and reset each respawn to RGB 32.
Items, viewmodels and front-end showcase entities keep their own spawn paths.
No saved-game format changed.

The control failed 346 simulation checks and both disc-client ambient checks.
After correction all 73 CTests pass; the simulation passes 1,977 checks, the
full PAL creature client passes 560, and the focused US client passes 59.
Matched engine captures change 7,536 creature pixels and 4,234 player-body
pixels, confined to the respective bodies. These are before/after port
captures, not retail comparisons. Native traces, controls, logs and images
are in `.agents/tmp/functional-parity/actor-ambient/`.

The staged Release executable and SDL3 match the current build, and PAL/US
BASE1 each pass a 90-frame headless smoke from `.install` with no warnings or
errors. No new unrelated runtime issue was found. Automatic approval review
rejected cleanup with "blocked by policy": 58 converted raw PPMs, seven test
saves and one superseded partial disassembly remain (22,202,850 bytes).
`cleanup.json` records the checked paths; each PPM has a verified lossless PNG.

## Player-body animation progress, 28 October

Body pose sampling no longer chooses moves, advances time, consumes RNG or
completes deaths. The client advances each owner's body on a positive game
tick, including bodies that no viewport draws. RUN uses horizontal wish input;
JUMP uses the successful jump impulse. ATTACK cannot override either, and a
new nonzero damage byte requests PAIN. Death and respawn update the same state.

`q2_player_anim_step` implements the complete native `0x8003CE14`, including
advance-before-install, strict end boundaries, jump holds and contact release,
terminal/loop rest positions, pain/death locks and repeated attack restarts.
Pain consumes the shared RNG before the installation lock; death draws only
on the first request. Native corpse think tests the previous animation flags
before advancing, so a newly completed death settles on the following tick.

Independent fixtures execute 4,080 complete animation calls on each PAL/US
executable, covering boundaries and sequential histories. They also execute
48 bounded request-selection cases per revision. The latter supply jump and
weapon returns explicitly; they do not execute those two producer functions
or a whole player think. Loader and player-binding execution establishes that
block D's three positions are multiplied by five, then Stand/Run's rest is
rewritten to start. Earlier claims in `model.h` and reconstruction note 51f
denying that loader conversion were incorrect and are now corrected.

Regressions cover all four owners, successful jump versus airborne movement,
real railgun damage and pain consumption, offscreen death/respawn, non-ticking
frames, and repeated pose sampling at 30/60/90/120 Hz display deltas. The real
Male2 model fixture checks all ten clips at start/middle/end. Its moving-and-
firing scene retains RUN where the old renderer selected ATTACK. The controlled
before/after framebuffers differ in 5,694 pixels, confined to the body. The
restored old chooser/pose fails the priority and read-only sampling checks.
Evidence is under `.agents/tmp/functional-parity/player-animation/`.

Validation: all 73 configured CTests pass, including 618 split-client and
1,979 simulation checks. The actual-model fixture passes 326 checks on each
disc; all 18 PAL split-support scenarios pass, including match completion,
Versus rounds and return to the multiplayer menu. The staged Release client
and SDL3 match the build hashes, `--version` starts successfully, and PAL/US
each complete 90 BASE1 frames plus 600 four-player MATRIX5 combat frames with
zero errors or warnings. `stage.json` records commands, hashes and reports.
Twenty-one redundant raw PPMs (7,987,515 bytes) were removed only after lossless
PNG pixel verification and path/link checks; `cleanup.json` records them.

The old pain-animation regression was also found to be absent from its test
program's main function. Its replacement and the new animation regressions
are now explicitly invoked. This coverage defect and the stale format claims
were separate findings from the rendering fix.

**Remaining animation/weapon boundary:** the client still uses shot-serial
changes for its ATTACK request. Native `0x8004EE0C` returns the last substep's
fire result at `0x800B2B7E`: the state machine writes zero or the idle-fire
result (`0x8004FC40`), and continuous-fire arms can overwrite it. Dry result 2
also requests ATTACK; a later zero substep can erase an earlier shot. The
view-weapon driver still runs on display updates. These producer/tick ordering
differences require native driver sequences and client regressions before
the overall player-animation item can close. The current fixtures do not
claim to validate that boundary or whole-game RNG ordering.

Two additional implementation gaps were found while reconciling source:

- `client_advance_view_weapon` supplied zero to aim-assist easing. The native
  target search and its firing direction are restored by the auto-aim follow-up.
- The projectile world-hit path passes a NULL surface normal to grenade
  impact. Its bounce arm requires a normal, so geometry contact detonates
  instead of reflecting the grenade. This geometry defect is corrected by
  the grenade follow-up below; additional projectile details remain open.

Other source comments identify candidates whose shipped-game effect still
needs qualification: secret deduplication and the secret chime's source
position; reconstructed creature-hit knockback points and vertical impulse;
the shared AI noise stand-in and path-corner scan order; BFG beam
area retention and actor effect-area refresh; first-matching-unit briefing
selection; and the fifth mission camera's out-of-table fallback. A comment
labelled "DEVIATION" is not sufficient evidence of a reachable retail defect.
These candidates remain explicit below until their callers and state histories
are compared. Legacy host saves that predate secret-history storage cannot
recover that history; this is a host-format compatibility limit.

## Grenade geometry follow-up, 28 October

Launcher and released hand grenades now run the shared native toss behavior.
Runtime entity boxes precede PrimaryColl, supply their contact normals and
withdraw the whole displacement before the hull query. Geometry reflects the
remaining displacement, applies the SDK's quantized square root and vector
normalization with restitution 2304/4096, and rests below the native speed
threshold. Moving tosses use three shared RNG draws for tumble; resting ones
skip movement and tumble. Blur vertices use the pre-tumble attitude.

A rebound no longer applies blast damage or spawns a fireball. It queues
`wep_grenlb1b` at the resulting position. Shootable geometry receives the
native three-point contact damage. The fuse is checked after movement and
contact, including a rebound on the expiry tick. Damageable actor contact
still detonates; geometry contact suppresses that tick's actor sweep. The
creature-projectile/player-hit branch also now creates the explosion model
and sound that were missing there.

The independent fixture executes 2,592 complete toss calls on each PAL/US
executable, with explicit collision-service outputs. Native SDK instructions
and tables execute; the fixture models their GTE SQR/GPF operations. This is
CPU arithmetic and control-flow evidence, not a hardware GTE capture or a
complete native collision-world comparison. All 45,302 weapon checks pass.
The simulation suite passes 2,027 checks, including both grenade types,
entity contacts, rest, actor priority, glass damage and expiry ordering.

The real-disc fixture passes 1,483 checks on each supported disc. MATRIX5
captures show the old first-contact explosion versus the surviving rebound;
BASE1 cold saves preserve a moving rebound and resting grenade, including
their flags, velocities, angles, fuse and subsequent shared-RNG history.
Evidence is under `.agents/tmp/functional-parity/grenade-bounce/`.

All 73 configured CTests and all 18 PAL split-support scenarios pass. The
staged Release executable and SDL3 match the build hashes, `--version`
starts successfully, and PAL/US each complete 90 BASE1 frames plus 600
four-player MATRIX5 combat frames with zero errors or warnings. Commands,
reports and hashes are recorded in `grenade-bounce/stage.json`.

The owner-exclusion and actor-contact gaps found after the bounce fix are
corrected in the follow-up below. Simultaneous sound ordering still needs
native sequence comparisons. Gib toss uses inferred
Euclidean root and normalization instead of the SDK arithmetic measured here.
Extreme SDK inputs outside the signed-positive table domain retain a defined
host fallback and are not qualified by these cases.

## Projectile actor contacts and save continuation, 28 October

The independent fixture executes 768 bounded grenade owner-gate cases, 3,072
complete actor queries and five named integration probes on each verified
PAL/US executable. Both revisions agree. Grenade2 and released Grenade3 now
permanently clear their owner-ignore mask after the pre-move position leaves
the owner's world bounds expanded by 40 in X/Z; the native containment check
ignores Y. The query excludes an ignored owner before scanning, so it no longer
hides another valid target by selecting the owner and discarding the result.

The complete native query does not filter damage immunity. Its integer root,
strict endpoint gate and successive clipping differ from the older query;
the latter disagrees with 860 of the 3,072 fixtures when comparing selected
actors and clipped points. All five live projectile kinds now use the measured
query and retain its clipped point for damage and effects. Damage rejection is not equivalent to
removing a collision body: a body can stop a projectile without taking damage.

`q2_combat_trace_actors` now matches all 3,072 native selected actors and clipped
points, including the native fractional accumulator's overflow. The combat
suite passes 3,767 checks. The owner helper matches all 768 cases and the weapon
suite passes 47,612 checks. A missing `s3` initialization in the launcher fixture
was found when those cases were first checked against the implementation. It
was corrected from the thinker's prologue, then both original executables were
rerun. These are CPU execution comparisons with modeled GTE
operations, not hardware captures. Evidence is retained under
`.agents/tmp/functional-parity/projectile-contact/`.

The simulation now includes the single player in projectile contact/fuse
candidates, including a creature grenade's timed explosion. A grenade touching
its owner applies only half self-splash, without a direct hit. The host capture
god mode still refuses damage while retaining the collision body. Player damage
uses the entity origin and the measured contact without the former extra
feet-origin conversion; splash visibility likewise resolves the canonical
player origin. The simulation suite passes 2,127 checks, covering all five
projectile kinds, immune blockers, all four player owners and a creature owner.

The real-disc return/save fixture passes 1,531 checks per revision. Before the
fix, the grenade passed through its owner with health 100 and no explosion.
The fixed run contacts at a relative Z of 287 and leaves health 46. Engine
before/after frames are retained. Cold saves preserve both armed and cleared
owner masks, including a cleared grenade that re-enters the expanded box, and
match eight subsequent ticks of positions, velocities, attitudes, cells, fuses,
health and RNG. The existing flags payload carries the state without a format
change; older host saves cannot recover a cleared mask they never recorded.

That continuation also exposed a separate restore defect: ZPOP rebuilt a
projectile's cell using SecondaryColl, then moved it through PrimaryColl.
In BASE1 it restored cell 235 instead of 161 and missed a later wall contact.
Restore now uses the projectile hull; the complete continuation matches.
The previous rebound/rest/cold-save fixture still passes 1,483 checks per disc.

All 73 configured CTests and all 18 PAL split-support scenarios pass. The
staged Release executable and SDL3 match the current build; `--version` starts
successfully. PAL/US each complete 90 BASE1 frames and 600 four-player MATRIX5
combat frames with zero errors or warnings. `projectile-contact/stage.json`
records commands, hashes and reports. The matched before/after engine frames
change 110,689 pixels around the returning grenade's explosion; they are port
captures, not matched retail framebuffers.
Twenty-three redundant raw PPMs (8,737,113 bytes) were removed after lossless
PNG pixel verification and path/link checks; `cleanup.json` records the files.

**Still open:** hitscan and AI consumers of the older cylinder helpers need
their own migration and integrated qualification. The bolt trail and impact
sequence identified here is corrected by the follow-up below. Other projectile world/contact ordering,
simultaneous sounds, gib SDK arithmetic and extreme math domains remain in
the inventory. These contact and save fixes do not establish whole-frame parity.

## Bolt flight and impact sequencing, 28 October

The old comment claimed the trail used the committed endpoint, but the call
still passed the old position. The light also ran before movement, and expired
or actor-contact bolts emitted a normal flight trail. Actor hits additionally
emitted the world spark burst before blood. These extra draws changed later
particles and weapon randomness.

`generate_bolt_reference.py` now executes the complete PAL/US bolt sweep at
`0x80047C6C` and its blood spawner. Both revisions agree on 192 cases: lifetime
boundaries, clear flight, actor contacts, type-2 entity contacts shielding an
actor, hull impacts, flag combinations, negative/odd displacements and signed
halfword overflow. The native actor query runs unchanged. Entity contacts,
cached hull results, output allocation, damage and sound are explicit hooks;
zero views skip body packet submission. These are control-flow and effect/RNG
fixtures, not hardware captures or cached-hull equivalence tests.

The bolt path now follows those decisions. Expiry emits nothing. Type-2 solid
contacts precede actor damage, so a door shields the actor behind it. Actor
contacts emit the native blood pair, including immune collision bodies, without
an extra spark pair. The native type-2 impact branch retains the previous bolt
position for its sparks. Clear flight commits before lights and trail; hull
impacts retain that frame's flight effects before their spark pair. Impact-bit
gating and the otherwise-unused larger-light bit are covered independently.
The movement delta now uses the native signed-halfword truncation, and the
trail avoids signed-left-shift overflow while preserving native rounding.

Trail and impact draws now share the bolt's saved combat RNG stream. The first
test draft compared the separate global stream and did not seed the combat
stream; that fixture setup was corrected before accepting results. The wider
port still has separate combat, effect and global gameplay streams. Unifying
their native call order and save continuation is a remaining parity gap, not
something these isolated sweep comparisons establish.

`test_sim` passes 5,903 checks, including every fixture's position, liveness,
actor damage, lights, particle counts, anchors, ramps, velocity/offset hashes
and RNG result. The disc-backed BASE1 test passes 1,587 checks on both PAL and
US, captures the real trail, and compares 32 uninterrupted/cold-loaded steps
through impact and retirement, including cell and both saved RNG states.
The old BASE1 build fails the trail-anchor and light-position checks by 480
world units. Evidence is under `.agents/tmp/functional-parity/bolt-sequence/`.

All 73 configured CTests and all 18 PAL split-support scenarios pass. The
staged Release executable and SDL3 match the build, and `--version` starts.
PAL/US each complete 90 BASE1 frames and 600 four-player MATRIX5 combat frames
with no warnings or errors. Commands, hashes and reports are in `stage.json`.
The matched BASE1 port captures change 384 pixels along the six-particle
trail; they are not paired retail framebuffers.

Twenty-one raw captures were converted to pixel-identical PNGs. The cleanup
manifest also identifies an obsolete root-level `disasm` file whose SHA-256
matches the PAL executable segment, a disposable smoke helper and two
superseded status-build logs. Automatic approval review rejected the removal
command as "blocked by policy"; all 25 files remain, with `removed: false`
recorded in `cleanup.json`. No alternate deletion was attempted.

The cached native hull marcher, posed-model contact refinement, body packet
submission on the final hull-impact frame, non-type-2 entity contacts, noise
and simultaneous sound ordering still need integrated qualification. The
numeric fixture intentionally exposes its hooks instead of claiming those
paths are covered.

## Weapon driver, hitscan and deviation review, 29 October

**View-weapon driver.** 0x8004EE0C's only caller is 0x8003AD98 in the live
player think, which reads the frame's dt global 0x800B2DB4. Each substep calls
the state machine 0x8004F87C, and every one of its exits stores the result
halfword at 0x800B2B7E. 0x8004FA58 and 0x8004FAB0 store zero; 0x8004FC40
stores `s4`, which is zero unless the idle arm called the fire function at
0x8004FB30. The frame driver 0x8004FEE8 receives that address and the
machinegun, chaingun and hyperblaster arms overwrite it with their own fire
result (0x8004FFE8, 0x80050214, 0x800502E0). 0x8004F6D4 returns the last
substep's value, and 0x8003ADA0..0x8003ADB4 requests ATTACK for any nonzero
low halfword. Native fire functions return 1 for a shot (the blaster's
0x8004C1A4), 0 when the spawn failed and 2 when dry. The port's own enum numbers
a shot 0, so `q2_viewweapon.result` keeps the console's encoding.

The client now runs the driver once per logic tick with that tick's dt for
every player. The body chooser reads `q2_vw_result` instead of a shot counter.
The selection fixture was extended to fire result 2: native requests ATTACK
for it in all 48 relevant rows, matching both PAL and US. `test_viewweapon` pins
the result's life: idle shot, the next call's clear, the stale value on a zero
step, dry 2, an arm's round, and an arm's round erased by a later quiet
substep. The old counter also advanced on attempts the refire clock refused.
Holding a fed railgun for 300 headless PAL frames, the old build posed ATTACK
on 168 frames with 7 shots and the new one on 156 with 6. The muzzle test now
requires the shot on the frame that takes a tick. A frame between ticks fires
nothing, where the old build fired and lit the muzzle on it. A new MATRIX5
regression drives a dry click through the real client loop. It passes on the old
build as well, because that build's counter also counted dry attempts, so it is
a regression check rather than a control.

**Driver write order, 5 November.** `generate_viewweapon_driver_reference.py`
executes the whole PAL and US driver: the substep loop, the state machine, the
model-move driver 0x80050454, the frame driver, the key reload, the barrel ramp
0x8004FC78 and the dry pass's 0x800506C4/0x80050758. After each call with a
held hand grenade it also executes that grenade's think 0x8004A368 in its held
state. It uses a synthetic bank with the retail key counts and events,
synthetic move records, and scripted fire answers 1, 0 and 2.

The 133 sequences cover all eleven weapons, dt 1, 12, 30 and a mixed 1..30
pattern, holds and releases, mid-burst and double-tap selections, and quad.
They also cover moves frozen outside FIRE, swaps with a move on the record, and
grenade cooks, re-presses and failed spawns. That is 7,838 calls and 594 fire
calls, identical between revisions; 1,357 calls have a move on the record. The
HEAD driver diverged from the first 78 sequences in 71 (2,419 calls).

The native order per substep is: `min(left, dt)` comes off the clock, then the
state-machine pass runs. The pass, not the loop, advances the frame when the
key is spent. The idle arm can fire on any substep, not only at a boundary.
Then come the move driver, the frame driver, the key reload when frame or state
moved, and the ramp. The display is computed once after the loop.

The move driver returns before it reads the record unless the weapon in hand is
3, 6, 7, 8 or 11 (0x800504D4) and the state is FIRE (0x80050508). So a move
advances and starts only inside a fire clip. One still playing when its clip
ends stands at its position through IDLE, LOWER and RAISE, and resumes on the
next fire clip. The event that starts a move is read through the clip the
substep began with, so a fire clip's first-key event starts one substep late.
A swap writes +256 and nothing else (0x8004FA3C/0x8004FA44): the record +736
and flags +258 carry over to the new weapon.

The held grenade's think charges +76 by `dt*6` at position 380. It primes on
`pos >= 261` against its mark and throws on `pos >= 411`, then writes the mark
+740 = pos - 1 (0x8004A42C-0x8004A544). The cook arm pins only while that mark
is below 380 (0x80050404), so a re-press past 380 does not drag the arm back.

The port now runs that loop. The following port behaviours were wrong and are
fixed:

- the machinegun's held wrap loaded key 2's clock;
- the LOWER hold replayed its last key instead of halting (0x8004FA50);
- an idle dry answer set the latch instead of asking again;
- a spawn that failed (0) did not play the fire clip;
- the chaingun's released rate was written only at frame 9 (0x800500A0);
- the hyperblaster's accumulator was cleared on frame 6;
- a new shot reset the +218 cache, +44 and +52;
- the constructor's +44/+218 of 1 were missing;
- the countdown was decremented on the frame it was armed (0x8004ECF0 against
  0x8004ED54);
- a playing move advanced in any state;
- a swap cleared the move record;
- the cook ignored +740;
- the grenade's crossings and charge were taken per substep from the arm
  instead of once per frame from the held grenade's mark, and ran with no
  grenade after a failed spawn.

Base and display arithmetic now matches the native `mult`/`div`/halfword form
without clamps. `test_viewweapon` drives every call twice. It matches the fire
calls (substep, arm, state, frame, clock, rounds) and the end state. It checks
all six bases, the display, the barrel, the rand state, sound, quad and swap.
It also checks the move position, flags and record, the +740 mark, and the
grenade's charge, release and liveness. The first pass asks inside the
substep. The second reports before the call the way
`client_advance_view_weapon` does. Mutants that advance a move outside FIRE,
clear the record on a swap or ignore the mark each fail hundreds of checks.

Limit: the dry pass's auto-select is in-driver only through
`q2_viewweapon.auto_select`, which the client does not set. The client still
reselects from `refire` a tick late, and its `q2_vw_select` arms the 70-tick
countdown where 0x800506C4 does not. The port therefore stops asking after a
dry pass, as the console's next pass lowers instead.

*Stale, corrected 16 November:* the same commit (`63260d1`) set the hook. The
client installs `client_vw_auto_select` on every player's driver before each
call (main.c). That function picks the weapon inside the dry pass and carries
`vw_last_weapon` along, so no 70-tick countdown is armed. The refire value is
now only drained. The `hand_live` sentence below is stale for the same reason:
VWPN chunk version 2 writes and reads `hand_live` (save.c), and the 0.3.0 notes
say a held grenade survives a save.

The grenade's think is placed after the driver in the same frame, the client's
order; the console's entity order was not traced. (Since traced by the JAIL2
oracle run: the release is handed over a frame after the 411 crossing, and a
thrown grenade moves at its object slot's turn; see "Frame 322 to 338" and
"Frame 338 to 376" in the 4 November section.) The thrown grenade's flight,
its fuse expiry (0x8004AA1C, mirrored by `q2_vw_hand_grenade_expired`) and the
throw sample are outside the fixture. `hand_live` is not in the save chunk, so
a held grenade restored from a save stops thinking. PrimaryBFG 0x8004B2B4
writes the gun's move fields from the BFG projectile's think; the port has no
counterpart. The shotgun's +695 cock path in 0x80050454 is left to the client's
`cock_pending`. The fixture has no hardware timing and no real fire functions.

**Hitscan.** Every native instant weapon calls LineIntersectCreCylinder
0x800544EC, the routine `q2_combat_trace_actors` reproduces, from the world
trace's stop to the shooter's ignore argument. The bullet does this at
0x8004891C, the rail at 0x80049318, the mission laser at 0x80048F8C and the
creature laser at 0x80049AA8. The rail makes one query and one DoDamage
(`a3 = 3`, 0x80049334), so it does not penetrate. The query does not filter
`takedamage`, so an immune body stops a round and shields what is behind it.
`q2_combat_hitscan` implements that shape; the player's bullets and rail, the
creatures' rounds and rail, and both lasers use it. The player's bullet blood
had been placed at the world fraction, on the wall behind the creature, and is
now placed at the entry. `test_combat` and `test_sim` now pin a single rail
victim, immune shielding and entry-ordered selection, replacing assertions of
the old behaviour.

**Knockback.** DoDamage forms `target+0x54 - point` (0x80057EF0..0x80057F28),
and +0x54 is the mid-body origin. `q2_sim_hurt_player` built the player's
actor with the feet there. A reconstructed "blind" point 286 units back toward
the shooter then cancelled the error, so every creature round pushed
horizontally. The actor now carries the origin, the reconstruction is gone,
and rounds pass their real entry point. A level round pushes 533 units back
and none vertically; a round from 1,200 units above pushes 275 back and 456
down. Only mods 3, 13, 15 and 18 read the point as a direction. Still open:
for a client target the bullet arm adjusts the entry with GenMissileHitPlane
(0x80048930..0x80048954) against the previous frame's view plane, a shift of
at most a few dozen units per axis. That adjustment is not reproduced.
(Reproduced 31 October; see "GenMissileHitPlane, and the overflow that is its
behaviour".)

**Drowning.** 0x8003D358 `slti v0, a2, 3601` / `bne v0, zero, 0x8003D3E0`
takes the 750-tick ambience arm while air is below 3601. It drowns at
`air >> 10`, capped at 7, only once air reaches 3601. The port had the arms
reversed. A submerged player took 0..3 points per pass for twelve seconds
and then nothing indefinitely. `test_sim` now checks no damage below 3601,
three to seven per pass after it, and continued damage.

**Smaller corrections.** Gib rebounds use SquareRoot0 0x8008A7E8 and
VectorNormal 0x8008A588, as the shared toss mover does (0x800466F4,
0x80046A14). A 3200 rebound becomes 1798, not 1800. The BFG beam's far end is
the target origin plus `(572 - height) / 2`, truncated toward zero
(0x80048D4C..0x80048D74). The secret chime plays from the entity origin
(`s2 + 84`, 0x80028FA0), not the feet.

**Qualified as equivalent or unreachable.** These verdicts come from native
reading and shipped-data censuses; no fixture executes them.

- Secret deduplication: 33 of the 34 INSECRET items are fired by volumes in
  one-shot records (flags 0x48 or 0x50) that nothing re-enables. BASE0's crate
  record fires once.
- Briefing unit: every campaign map's strings carry exactly one unit, which
  equals its level-table id.
- Path corners: native uses linear scans, not an area tree. Every map has at
  most one PathCorner group with at most 32 corners, and no duplicate
  positive targetname.
- Actor effect area, and the BFG beam's area while the beam is refreshed.
- Muzzle roll: RotMatrix is Ry·Rx·Rz with roll innermost, so the native fire
  matrix and the port's camera transpose compose identically. A one-unit
  rounding difference remains: RotateS floors in the Y-negated frame.
  *Closed 4 and 16 November:* the Y negation (`1e63c2e`), then the matrix
  itself, which is now RotMatrix's (Data-global census and parity items,
  16 November).

The unit-five board camera is reachable through BOSS2 record 0xC0. It reads
the level table's static first entry, and the port keeps the player camera as
host policy.

**Identified, not yet corrected:**

- Player noise; corrected in the next section.
- The BFG beam freezes its endpoints for up to about four ticks when a
  refresh is skipped; native recomputes them every frame (ProcessSplurges).
  This is visual only. Corrected 31 October; see the section below.
- The AI body clip (aiworld.c) still uses the older cylinder arithmetic. Its
  list order against native list membership is unqualified.

  **This first clause was already stale when it was written.** The clip's
  narrow phase has called combat.c's shared transcription of 0x800544EC since
  `ff7795c` (`aiworld.c:103`, `q2_combat_cylinder_interval`); what that commit
  kept separate, deliberately, is the FILTER, because the shot path rejects on
  `takedamage` and 0x800545E8 skips only the ignore entity. The second clause
  stands: list ORDER against native list membership is still unqualified.
  (Qualified 4 November by measurement: membership now follows gitrace, and
  reversing the order changes none of 29,568 sweep values; see "The AI body
  clip" in that section.)

All 73 CTests pass. The disc-backed muzzle, weapon (grenade, projectile
contact, bolt, auto-aim), save, player-animation and split-screen suites pass
on both PAL and US.

## Player noise, 29 October

PlayerNoise (0x80062B80) returns in multiplayer (0x800AEBCC) and for a
NOTARGET player (0x80062C14). On its first call it spawns two entities
(0x80062C30, 0x80062C4C): class 201, owner the player (+0x48), svflags 1, and
no client and no object, so no health. It keeps them at who+0xC8 and +0xCC.
A type below 2 goes to `sound_entity`, type 2 to `sound2_entity`
(0x80062C68). The noise is moved to `where` and stamped with
`teleport_time = level.time` (0x80062CA0..0x80062CD4). The port pointed both
slots at the live player stand-in, and three behaviours followed from that:

- FoundTarget publishes a sighting only for a client (0x8005D11C), so a
  hearing creature woke others with a sighting it never made.
- FindTarget's "already got one" (0x8005D4A4) returned before any sight
  check, so a creature hunting a "noise" never re-saw the player.
- While the player kept firing, each shot refreshed the 50-tick window, so
  hearing creatures held fire indefinitely.

`q2_creature_world` now owns the two noise entities, `noise[0]` and
`noise[1]`. FindTarget refuses a heard noise whose owner is NOTARGET
(0x8005D4FC).

The sim raises the requests where the console calls PlayerNoise:

- Type 0 at the entity origin for the jump (0x8003E208), the dive
  (0x8003D2B8) and surfacing (0x8003D460). The dive's noise comes before the
  splash cooldown that can skip its sound. Wading in makes none.
- Type 1 at the shot's start from nine fire functions. The hand grenade's
  and the BFG's make none.
- Type 2 at the end of a player's bullet after its blood or puff
  (0x80048998..0x800489AC).
- Type 2 at a player's bolt hitting the world. This comes from both arms of
  ProcessMissiles_Many's hull impact (0x8004861C, 0x80048650); a bolt
  striking a body makes none. (Wrong; corrected 4 November: DoNoise runs on
  every arm through 0x80048608.)

The client hands these requests to the creature world once per frame.

Cold saves write CAIS version 6, which adds both noise entities' position
and stamp, and references to them from the alert slots and creature targets.
Versions 1..5 still read. Zone history captures a noise reference as none.
Each zone keeps its own AI clock, so a carried stamp would be meaningless,
and a returning creature then has no enemy, which is what a stale noise
leaves it.

The 50-tick expiry reads the noise's health through its null object pointer
(0x8005DE48). That is undefined native state; the port's zero health makes
the creature give the noise up. This matches the expected kernel-RAM read,
but no hardware trace has confirmed it.

Two new `test_creature` regressions cover the entities, the channel split,
the frozen position, the NOTARGET early-out, no sighting propagation,
re-sighting the player, and expiry. A control build pointing the slots back
at the player fails 11 of their checks. `test_save` round-trips a noise
entity through disk. All 73 CTests pass. The disc-backed suites pass on PAL
and US, including the full 851-check creature client.

The table below compares 1,500-frame headless `--demo` PAL runs of the
previous commit (`0b5d7dc`) with this change:

| Map | Creature rounds before -> after | Outcome |
| --- | --- | --- |
| WASTE1 | 0 -> 93 | Before, three creatures hunted the player but never fired; after, the player is killed by a rail |
| JAIL2 | 82 -> 109 | Hits on the player rise from 4 to 12 |
| BASE2 | 29 -> 42 | The player dies in both runs |

These are port demo runs, not matched retail traces.

## Three named gaps, 31 October

This round took the three items the table above named as closable and closed
them, and found that one of its own claims had gone stale.

**The BFG beam's ends are live.** `ProcessSplurges` (0x80048CA8, QUAKEMIS.C) is
one function and it does four things per record per pass: subtract the frame
delta (0x80048CE8), pose the near end off the owner through
`GetAbsoluteModelVert` (0x80048D0C — a negative clip takes the owner's own drawn
position at +0xA4, 0x8006CD98), resolve the area from that owner through
`GetFireLocSpace` (0x80048D24), and read the far end off the target entity's
+0x54..+0x5C raised by `(572 - target+0x96) / 2` (0x80048D4C). The port had the
timer and the submit but kept the two ends the refresh was handed, so a beam
froze the moment `BFGSpecial` stopped re-arming it — when the ball lost sight of
a body, and for the whole tail of each 45-tick timer after the ball had moved
on. `q2_fx_timed_bind` is those two pointers as a hook; the sim answers it from
the projectile slot and the live target list. A 600-frame headless `--demo
--watch --shoot --weapon 11` run of WASTE4 zone 1 queues 154 beams before and
after, and re-derives 62 of them where it re-derived none; 8 of 60 captured
frames differ, the largest by 2,800 pixels.

DEVIATION, stated: native holds raw entity pointers and reads them whatever has
become of the entities, so a beam outliving its ball reads a recycled record.
The hook can say "gone" instead, and the last resolved ends then stand. An
attached record — the Parasite's style-4 beam — is still refreshed by
`client_cre_beams_update` once a display frame, because only the client can pose
its owner's vertex; the resolver declines those rather than resolving them twice.

**A model entity carries a geometric scale.** `QuakeGenExplosion`'s third
argument reaches `MyScaleMatrix` (0x80055F3C, MYMATRIX.C) at 0x8005A96C with
entity+0x2C0 as both source and destination, multiplying all nine elements by it
in 1.0.12. Every caller passes 4096 but the gib dispatcher's two `Explosion`
arms (0x8007CF18, 0x8007D010), which pass 2048 — so a Boss2's, Flyer's, Hover's
or Strider's fireball is half the size of a rocket's. The header recorded this as
NOT REPRODUCED because `q2_entity` had no draw scale (`scale` is the +0xFC light
intensity). It has one now, spent as the model instance's uniform scale, and
`instance_scale` was given MyScaleMatrix's own round-toward-zero
(`bgez` / `addiu 4095` before the `sra 12`) in place of a floor — a unit per
negative matrix element, which at half scale is a 4096th of a turn of tilt.
ZPOP gains version 6 for the field; versions 1..5 read as 4096, which is all
they could ever have held.

**GenMissileHitPlane, and the overflow that is its behaviour.** COLL.C's
0x80054BD4 moves a hit point onto the victim's own view plane before DoDamage
sees it, and only a client has one: both callers load `entity+0x0C`, dereference
it and pass that record and `record + 52`. `UpdateWindowStuff` (CAMERA.C
0x80037F10) fills it at the end of each camera pass — `MYRotMatrixYXZ2`,
`ReverseMatrix`, then `RotateS(transpose, {0,0,4096}, view+58)`, so +58..+62 is
the camera's forward and +52..+56 is that over eight. The plane therefore sits
512 units in front of the eye, facing it, and what a shot reads during the
game's frame is the plane the previous frame left.

It reads as a ray/plane intersection and it is not one. 0x80054CB0 is `mult v0,
v1` then `mflo t1`, so the numerator handed to `div` is the LOW 32 BITS of
`dir[k] * num`. `dir` is the shot's full-length direction — the bullet arm's aim
shifted left two, 16384 units — so the product clears 2^31 once `num` passes
131072, which is 32 units of travel, and the body query puts the entry point on
the victim's 286-unit cylinder. In play the product always wraps: head-on from
the skin the point moves 30 units, not the 226 that would put it on the plane.
That bound is exactly the "few dozen units per axis" this audit had estimated,
and it is why the arm is transcribed instruction for instruction instead of
written as the intersection it resembles. `q2_combat_missile_hit_plane` keeps
the `addu` wraps and the toward-zero divides; `test_combat` pins both the
non-overflowing case and the wrapped one, the `n . dir >= 0` gate that leaves a
shot from behind alone, and the un-ticked view that projects nothing.

The port applies it on the creature-bullet arm (0x80048930..0x80048954), which
is the one the audit named. `--report` now counts `creatures.player_hits` and
`creatures.player_hits_projected`: a 900-frame JAIL2 zone 0 `--demo` run
projects 3 of 9, and BASE2 and WASTE4 project none of theirs because every round
reached the player from behind their own view plane. The projectile arm's call
(0x80047E94..0x80047EB8) and its `LineIntersectCrePlane` fallback are read and
NOT applied: the projected point feeds `ProcessMissiles_Many`'s later reads at
0x80047EDC, so applying it wants that function's ordering established first.
(Applied 4 November with its LineIntersectCrePlane arm; see "The projectile
arm's contact point".)

**And one of this file's own claims was stale.** "The AI body clip (aiworld.c)
still uses the older cylinder arithmetic" was true when it was first written and
not when it was last repeated: `ff7795c` moved that narrow phase onto combat.c's
transcription of 0x800544EC and said so in its message. The list-order half of
the same bullet still stands. Corrected in place above rather than deleted,
because a stale claim that was carried forward twice is worth leaving visible.

Validation: all 73 CTests pass, including the three new regressions. The
disc-backed creature, weapon, muzzle, save and client-effect suites pass on both
PAL and US. `.install/q2psx.exe` is staged from this tree and completes a
120-frame WASTE4 capture with zero errors and zero warnings.

## The screen for a controller that went away, 31 October

Found by the symbol-table census rather than by reading code: of the 1,037
functions `/MAIN.SYM` names, only eleven are cited nowhere in this tree, and
four of them belong to one flow — `InGame_GOTO_REINSERT_CONTROLLER`
(0x8001D200), `FrontEndCheckForReinsert` (0x800204F4),
`InGame_PrintMemCardMessage` and `ControlGetPortName` (0x8001FB3C), all
QFR_SING.C. The first two are the console's lost-controller screen, and the
port had the page's data without ever entering it.

**Where it comes from.** `GameCheckPaused` (QUAKE.C 0x8003E538) walks every
player each frame with `SnapShotPadViolation` (INPUT.C 0x80032DCC) at
0x8003E6C4..0x8003E6F8. The first non-zero answer breaks the loop at
0x8003E850: the pause word is set, the player index is stored, `killallsounds`
runs (0x8003E860) and 0x8003E870 enters the page with three arguments — the
violation kind, the port byte the query wrote, and the player.

**What the page is.** 0x8001D238 enters page 38 OUTRIGHT, so no pause page is
built underneath it; 0x8001D41C appends the shared empty terminator table that
every text-only page uses. Two of the three rows are then rewritten. The middle
one is the literal "MULTI TAP INTO" for kind 3 (0x8001D278) and otherwise
"%s INTO" with "CONTROLLER" for kind 1 or "MOUSE" for anything else
(0x8001D284..0x8001D2AC) — note the else: an unnamed kind still says MOUSE. The
bottom one is "CONTROLLER PORT %s" with `ControlGetPortName`'s answer
(0x8001D378), which is "1" or "2" with no multi tap and one of "1-A".."2-D"
with one (0x8009B48C against 0x8009B4AC / 0x8009B4B0). Finally 0x8001D42C
installs `FrontEndCheckForReinsert` as the page's per-frame hook, and that is
the ONLY way off it: no row carries an action and the page has no back action,
so neither X nor triangle does anything. The hook asks the query again and, on
a zero, calls `InGame_GOTO_PAUSED` (0x8001FD88).

**What the port did instead.** `SDL_EVENT_GAMEPAD_REMOVED` opened the PAUSE
menu. That is the right screen at the wrong time — it is what the console shows
when the device comes BACK — and it offered RESTART LEVEL and QUIT GAME to a
player with nothing to drive them with, while saying nothing about what had
happened or which port to look at.

**What it does now.** The removal raises page 38 with the device and the port
named, kills voices first as 0x8003E860 does, and holds: START and Escape are
both refused over it, so a second player or the keyboard cannot dismiss a
screen that is waiting on somebody else's pad. When the pad is back the
per-frame check hands over to the pause page, which is page 43 in a match and
26 otherwise.

DEVIATION, stated: the port learns the violation from SDL rather than by
polling `SnapShotPadViolation`, which is the same fact arriving from the other
direction, and it has no multi tap. `ControlGetPortName`'s rule is applied as
the console's own hardware rule rather than invented — one or two players need
no tap and are ports "1" and "2"; three or four cannot be played on that
machine without a tap in port one, and are "1-A".."1-D". Nothing an SDL pad
carries names a socket, and a USB socket number would be a different fact from
the one the screen asks the player to act on. Only kind 1 is reachable here:
the port's mouse is not a pad the engine can lose, and there is no tap.

One table correction came with it: page 38's record in `pages.c` carried no
second table address where 0x8001D41C installs the shared empty one.

Validation: `test_menu` adds the composition, the three violation kinds, the
empty port name, the "no button leaves the page" sweep and both arms of the
check; a control build with the composition removed fails five of them.
`test_client_menu --reinsert` drives the whole cycle through the real client on
BASE1 — pad added, frames drawn, pad removed, four frames held with the page
still up, pad back, pause page — and writes the three captures. All 73 CTests
pass, and the menu suites pass on PAL and US.

## RESTART LEVEL and the level-start copy, 2 November

This was found by a symbol-table census that also counted a function as covered
when any address inside it is cited. `ReloadAutoSave` (QUAKE.C `0x800400A8`,
1,376 bytes) was cited nowhere, by name or by address. It turned out to be the
whole of RESTART LEVEL, and the port's version of that row did something else.

**What the console does.** The death and pause pages park 21 (RESTART) and 20
(RESUPPLY) at `0x8001FE48` / `0x8001FEEC`. QuakeLoop's tail runs OnLeavingZone
(`0x80039138` → `0x8007CB8C` → `0x80078D1C`), which writes the dying zone's
blocks as any exit would. The outer loop then calls `RestartLevel(0)` or
`RestartLevel(1)` (`0x80018788` / `0x8001876C`). `RestartLevel` (`0x80040608`):

- calls `RestoreLevelStartState` (`0x800806C8`), copying 7,168 bytes from
  `0x800E47A0` back over save memory at `0x800E65A0`, which overwrites the
  blocks just written;
- for a resupply only, opens `"PlayerSave0"` and edits it (below);
- calls `ReloadAutoSave`.

`ReloadAutoSave` reads the restored record: the level name at block+28, the
position at block+52..60 (y raised 286), the yaw at block+66 and the zone digit
at block+20. It builds a synthetic start position named "Reload Start" at
`0x800C8CB4`, makes that the arrival, and sets the state word to 3, so the
reload's OnLeavingZone writes nothing (`0x80078D58`).

The copy is `StoreLevelStartState` (`0x80080620`). InitLevel calls it at
`0x80070F94`, after OnLoadZone, on every full load: a new game, a LOADMAP or a
unit change. `0x80070F80..0x80070F8C` skips it when the arrival reads "Reload
Start", so a restart's reload keeps its copy. A zone gate never reaches it:
LoadZone (`0x8007901C`) is OnLeavingZone and ReloadLevelData, and InitLevel is
not part of that. Restart therefore returns to the level's start, in whichever
zone the player died. `InitialiseQuakePlayer` writes `PlayerSave0` back after
spawning (`GamePlayerLoadSave(…, 1)` at `0x8003B6B0`), so the copy holds the
arrival point. Save memory carries every map's EVE_ blocks, the creature
batches, the unit's mission words, and the player record. That record holds
client+72..+223 at block+76, the entity's health, position and angles, the
level-clock word `0x800B29D4` at block+380, and the six tally rows at
block+228.

**What the resupply edits.** `RestartLevel` indexes block+16, so its offsets are
the client record's minus 12 (`0x800406EC..0x800407E4`):

- for ids 2..11 whose owned bit (`0x8009DC2C`) is set, ammo of the id's type
  (`0x8009DC5C`) is raised to half the BASE capacity at `0x8009C5C8`
  (`sll 16 / sra 17`); the tier is never read;
- health is set from the cap (client+0x48);
- a class byte other than 1 or 2 becomes jacket, with flags `& ~0x6000 | 0x1000`;
- armour rises to the jacket record's maximum (`0x8009C5ED`, 50), whatever the
  class.

**What the port did.** It reloaded `c->zone_index`, the zone the player died
in, with the carry flags down. `q2_sim_spawn` then handed out the blaster and
100 health, except on the map the session was launched into, where the derived
launch loadout stood in. The arrival rule placed the player at that zone's
first start position whenever the arrival lay in another zone. The dying
zone's event block was carried into the reload, so doors and spent records
stayed as they were at death. RESUPPLY spent a continue and then took the same
path.

**What it does now.** `client_load_zone` captures a saved game into
`c->autosave` at the end of every full load in single player. It skips zone
gates, saved-game and restart reloads, the front end and matches. The resident
zone is stashed into a scratch history, not the live one. RESTART and RESUPPLY
apply that save through `client_apply_save`, the card-load path, as the console
does. For a resupply, `q2_player_resupply` edits the save's inventory for the
duration of the apply and the copy is put back. What save memory does not hold
carries on: settings, cheat level, skill, the continues byte `0x800B335D`, and
the three random streams.

DEVIATION, stated: after a game is loaded from a file, a restart returns to
the loaded game. The console's card load is `ReloadAutoSave` too, so it also
skips the copy. A restart would then restore whatever the last full load left
at `0x800E47A0`: another level, or QFRONT's save memory when the game was
loaded from the title. In the second case `ReloadAutoSave` finds no record, and
the loaded level is rebuilt from empty save memory at the card's position.
Module clocks follow the port's existing saved-game policy for that case.

Validation: `test_playerdeath` pins the top-up arithmetic. The new
`test_client_population --restart` arrives on BASE2 from BASE1 carrying a
shotgun, picks up a chaingun, gains a secret and a unit word, goes through the
zone-1 gate and dies. It then checks that RESTART restores the zone, position,
yaw, clock, loadout, secrets, mission words and event store. It checks that
RESUPPLY tops up the same record, that a third restart gets the un-topped
record, that a cold-loaded save becomes the restart point, and that the legacy
reload kept for a session with no copy still lands in zone 1 with the blaster.
It passes on PAL and US. The native-lifecycle test now asserts that an
in-session restart rolls back a unit word set after entry, and that a restart
after a cold load keeps the loaded module state. All 73 CTests pass, as do every
`test_client_population` mode and `test_client_save --headless` on PAL. The
whole-disc `check_headless_disc.py --quick` sweep passes 163 of 163 on PAL. A
real-client run, `--map BASE2 --headless --demo --restart 360`, takes the HUD
from 97/48/28 back to the launch loadout's 102/50/28 at the entry point, with
zero errors and zero warnings. Captures are under
`.agents/tmp/functional-parity/restart/`.

**Census residues checked and found not to be gaps.** These names came up in
the same sweep and need no work:

- `monster_use` (`0x80062354`) is installed at entity+0x9C by `monster_start`,
  but no game code loads that field back. Only LevelBin modules call an actor's
  use, and the BOSS1 and LAB callers are the scripted RiderStand and DeadComm.
- `monster_triggered_spawn` (`0x800623D4`) is a bare `jr ra`.
- `IsEnergyWeapon` (`0x8005B8FC`) has no caller.
- The six `PrintMissionDetails` only print, through `PrintIdentityName` and
  `PrintBool`. The `InitMission*` functions that install them were not read.
- The `PSXB3ROCKS` family is bound, but no map declares it (userfuncs.h).


## Known differences from the console, 4 November

The first three of this round's items were closed on 4 November. The items
then left open (the single random stream, the driver write order, palette 91,
bits #25, vertex rule #2b, the muzzle rounding and the multiplayer missile
order) were closed on 5 November and are listed below. Every claim below was checked by executing the disc's own code
(the bolt fixture's R3000 machine) or by a whole-disc sweep.

**The projectile arm's contact point.** ProcessMissiles_Many takes the actor
query's entry and moves it before anything reads it (0x80047E84..0x80047ED8):
for a body whose `+0x0C` record has a view, GenMissileHitPlane against that
view's plane with the bolt's raw velocity (+0x52) as the direction; for a client
with no view record, nothing (0x80047EAC); for a body with no client,
LineIntersectCrePlane (0x800542A4). The result is copied into the bolt's origin
(0x80047EE8), which is the point DoDamage's knockback, DoNoise and
GenerateBulletBlood (0x80048B64) all read. LineIntersectCrePlane computes
`start + d * SquareRoot0(s.s - |(s x e) >> 12|^2) >> 12`. That is the closest
point on the line only when |d| is 4096. A 1200-unit step against a body 600
ahead comes out at 79, not at the skin, and executing the disc's own function
says exactly that. `q2_combat_line_cre_plane` transcribes it with the image's
wrapping arithmetic and toward-zero shifts, and `bolt_contact_point` applies
both arms.

DoNoise runs on every arm through 0x80048608, not only on the hull impact:
the flagged actor contact (0x8004861C), the flagged entity-box contact
(0x80048650) and the hull impact. The previous note said a bolt striking a body
makes none; the branches at 0x80047E7C and 0x80047F1C say otherwise.

The bolt fixture (`generate_bolt_reference.py`) now runs four victim kinds: a
client with no view record, no client, and two client view planes. It records
DoNoise's calls and position, giving 276 cases per disc, with PAL and US in
agreement. `test_sim` matches every one.

**Which frame's view plane.** QuakeLoop (0x80038E70) runs QuakeLogic and
ProcessCreatureBatches, then ProcessAllCameras (0x80038FD8, UpdateWindowStuff at
0x8003815C), then ProcessMissiles (0x80039000). So a creature's round, fired
from a think, reads the previous frame's plane, and a bolt reads the plane this
frame's camera pass has just written. The port refreshed the plane only at the
end of the player's tick, and its creatures tick after the sim, so the two arms
were swapped. The tick now runs a camera pass ahead of the combat tick and keeps
the earlier plane in `view_plane_prev` for the creature round.

**The AI body clip.** gitrace (0x8005BD3C) gates its actor pass on mask
0x02000000 alone (0x8005BF18) and hands 0x800544EC the frame's actor list
(0x800B2B90..0x800B2B98); that function skips the ignore entity and nothing
else (0x800545E8). The port's pass ran an older cylinder approximation and
dropped every non-solid body unless the mask carried 0x04000000. Neither rule is
the console's. It now runs the shot path's transcription
(`q2_combat_trace_cylinders`). Membership is `listed`: on the actor list,
corpses included until their dissolve gate answers (0x8007F728..0x8007F740).
That is kept separate from `solid`, which is the separation gate (0x800513F0).
Against HEAD, the whole-disc sweep changes only `creatures.blocked_body` in the
two SECURITY cases (69 to 66 and 17 to 14), which are borderline cylinder
contacts the approximation accepted.

The list's ORDER is the record-slot order of MoveModels (0x8006A4F0), which
walks the 48 records at 0x800CBA28 and calls each handler. Each handler appends
itself through AddCreToNextBumpList (0x800552B4), and InitialiseBumpListFrame
(0x8005525C) swaps the double buffer each frame. Slots come from GetNextCre's
free stack (0x8006C098, 0x800B2BAC), which items and model entities share. The
port does not model that allocator. Instead the order was measured: with every
0x800544EC caller's candidate order reversed, the full PAL sweep's 213 reports
(29,568 values) and every final frame are identical. Order decides only exact
ties and the rounding of a shortened segment, and neither occurs in that sweep.

**One random stream, 5 November.** The console has one generator: every call
of 0x80089E28 jumps to BIOS A(2Fh) rand(), one state for the whole program.
The port kept five: the gameplay stream, `combat.rng`, `fx_rng`,
`ent_world.rng` and the glint's `script_rng`. A `q2_rng` can now be BOUND to
the gameplay state (`shared`), and the sim binds the weapon, effect and entity
streams at init. The glint stays private, because BIGGUN seeds and draws from
its own module-local state (module+0x43B0), not from the BIOS. The multiplayer
spawn tie-break used a host LCG; it now draws rand(). `q2_rng_seed` always makes
a stream private, so a fixture or preview owns its generator; the shared state
is seeded only by `q2_random_seed`, the console's srand().

The seed follows the console. InitLevel's first act is
`srand(InSelfPlayMode ? 13 : GetRCnt(0xF2000001))` (0x80070E20..0x80070E34),
ahead of the level data, the spawns and RestoreSavedData (0x80070F50). The
client seeds at the same point of its zone load: 13 for a headless run, the
self-play arm, which keeps every capture reproducible; the host clock otherwise,
in the root counter's place. A load therefore does not restore the saved
rand() state. The RAND chunk and the CMBT slots are still written (all three
hold the one state) and read, but `q2_save_apply_game_rng` applies nothing.
Because normal play seeds from the root counter, the console's absolute
sequence cannot be observed outside self-play. The attract demo's levels now
take the self-play arm as well (`selfplay_active`, see below).
What can be matched is the structure: one state, every draw on the game
frame, and a reseed at each load.

*Corrected 5 November (`4ecf9b2`), noted here 16 November:* the expression
above is wrong. 0x80070DF0 loads the multiplayer word 0x800AEBCC, and
`beq v1, zero, 0x80070E30` takes `a0 = 13` whenever it is clear. The root
counter (`jal 0x80086EA4`, 0x80070E20) is read only for a multiplayer level
outside self-play (0x800B2A24 clear). So every single-player load, the campaign
included, seeds 13, and the console's absolute single-player sequence can be
observed. The client seeds 13 unless an interactive multiplayer game is
running (main.c, at `q2_random_seed`). It seeds only on a level load, never on
a zone stream inside the level (ReloadLevelData, 0x800793B8).

The draws that ran per DISPLAY frame now run on the logic tick, which is the
console's frame (QuakeLoop runs once per game frame):
- the teleport columns, 45 draws plus 4 per pad, which also spawned a group
  each displayed frame;
- the LAB and BOSS1 sweep velocities, 45;
- the mission lights;
- BIGGUN's lightning, which also advanced while paused;
- the title screen's scene lights.

On a host frame with no tick, the tick's result is redrawn without drawing
numbers: the teleport glow, the light jitter and the scene lights are cached.
`test_sim` checks that one draw from each bound stream advances the single
sequence in call order. The save tests now check that a load keeps the level's
seed.

**Closed later in the round (5 November):**

- **Weapon-driver write order.** See "Driver write order, 5 November" above.
  It is checked against 7,838 native driver calls over every weapon.
- **The muzzle's Y rounding.** Every player fire function negates the
  offset's Y around RotateS (0x8004C01C, 0x8004C04C). With RotateS flooring,
  the height is a ceiling in the port's frame.
- **Multiplayer missile order.** QuakeLoop runs every record's think, then
  ProcessMissiles and ProcessParticles. With `defer_missiles` the client runs
  `q2_sim_missiles_late` after the last player's tick.
- **Trigger bits #25.** `0x0100`, `0x0040` and `0x0020` only select which
  volume answers the first-match query (0x80050EE8..0x80050F7C). The player's
  consumer tests `0x1000`/`0x0200`/`0x2000` and never reads the result again.
  The port keeps the first match and the unmasked return.
- **Vertex rule #2b.** The drawer 0x800B1F90 writes each part's vertices into
  the scratch at vert_base * 8 and emits that part's faces in the same pass.
  That is last writer wins, as `q2_model_bake_indices` does.
- **Gun-arm palette 91.** The console's own BASE0 load, executed with its
  LoadImage captured, puts every texel of the arm's page and every entry of
  CLUT 91 exactly where the port decodes them. The texture data was never the
  difference. `test_vram_native` now compares the client's whole VRAM with
  the console's load for every level on both discs, rectangle by rectangle.
  Every gameplay map matches. The test exposed and fixed one difference:
  InitCluts uploads whole rows, so the slots after the last palette hold the
  buffer's following bytes. The darker arm in the one retail capture is
  therefore not texture data. With lighting already ruled out, that leaves
  the capture itself, which goes on the hardware list.

**Closed after that (5 November): the self-play attract demo.** The title's
thirty seconds (9000 units in QFRONT module+0x12DC0, US +0x12DD8, reset by
player one's pad word and drained by the frame delta through the page hook
module+0xC6AC) now run. At zero, 0x80101B08 puts up module page 19 with the
one-row table at module+0xEBC4 (US +0xEBD8), `DEMO OF GAME`, hides the title
objects, resets the player, sound and video settings and arms the engine's
delayed state change: twelve counted frames (0x8001F964), then state 10.
State 10 is GameSelfPlay (0x80041300, US 0x800412FC). It walks
SelfPlayMapNamePntr (gp+712) through Base3, Jail2 and Waste2 (0x8009D228, US
0x8009D47C), enters the level at the `SelfPlay0` start position and sets
InSelfPlayMode, so InitLevel seeds 13. Each level's init then reads
&InSelfPlayMode through engine+0x78 and, when set, writes a loadout (weapons,
selected weapon, ammo and, on BASE3 and WASTE2, health 45), skill 1, calls
SelfPlayOn (engine+0x58) on its recording (+0x8B4, +0x788, +0x7F4 on both
discs), sets NoInputTime to 900 and installs QuakeNextDemoLevel as the
no-input routine. The port reads all of that out of the module
(`q2_selfplay_scan`, src/game/selfplay.c) rather than restating it.

Playback is SwapButtons mode 1 (0x800323EC, US 0x800323E8). Each halfword
gives the frame's buttons (`& 0xFFF0`) and its length in video fields (the low
nibble, bits 3/0/1/2 worth 1/2/4/8), and the length replaces NewVcounts after
MainGameLoop's clamp. The terminator 0xFFFF, any real pad button or player
one's death ends playback; the zeroed NoInputTime then fires
QuakeNextDemoLevel at once, and its state 6 is ProcessGame's return to
GameTitle. So every demo returns to the title, whose own thirty seconds start
the next level. SpriteAnim(1) (0x80038820) draws the DemoSp overlay, a 64 x 20
sprite at (224, 20) stepping one cell per field through 48 cells of DemoSp2 and
then 48 of DemoSp1, through palette 79. `sim.dt_force` carries the recorded
delta into the tick. The recordings differ by region: PAL 1125 / 900 / 750
frames at 6 units a field, US 1350 / 1056 / 900 at 5.

`test_client_selfplay --headless <disc>` compares every recording's decode
with native SelfPlayOn / SwapAllButtons runs (`selfplay_reference.h`),
including the input, death and no-input exits. It then runs the loop through
the client: the countdown and its reset, the hand-off, the loadout, a
repeatable player position after 100 frames, the key-press exit with settings
restored, and the level order.

One host divergence: the console never restores the settings the demo
resets; the port puts the player's back when the demo returns to the title.

Limits: the port's creatures do not reproduce the console's encounters, so
on both discs the BASE3 and WASTE2 demos end early when player one dies there,
and the console's player presumably does not. JAIL2 plays its whole PAL
recording. (Superseded by the parity probe below: all six demos now match the
console to their ends. On the console too, BASE3's player one dies, at record
frame 526.) The magazine-demo arm and the record path (SelfRecordOn) are not
reached on a retail disc and are not modelled.

**Closed after that (5 November): every level's VRAM is the console's.** The
pending rectangles were one gap in the shared loader, not in the screens.
LoadInGameVram (0x8003FE20) uploads every image in its registration table on
every level load, in table order, through 0x80068FAC (the four 8bpp sheets) and
0x80069018 (the rest), both ending in 0x800691A4. The port uploaded only the
font atlases, the icon sheet and Squiggle. `q2_vram_upload_registered` now runs
the table, apart from the three icon sheets, which the session picks. That puts
the logo and screen pictures, the pad diagrams and the DemoSp pages where the
console's loader puts them. The QENDMIS palette block differed only in palettes
0 and 4: the uplink screen opens during the port's load and writes the unit
tint and the globe palette (module+0x3ED4), where the console's fixture still
shows the section's 0x8000 placeholders. `test_vram_native` checks those two
against the module's data and the rest against the native hash. All 530
rectangles of all 45 loadable maps match on both discs, with nothing pending;
the regenerated fixture adds MATRIX8, which the interpreter can now load.

**Closed after that (5 November): three behaviours the residue pass found.**

- **The help computer after a demo.** The end of playback stores 3 into player
  one's pad mode word (record +0x2C8, 0x800D5EF8 PAL; 0x8003281C and
  0x800328AC), and its only other writers are SelfPlayOn (1), SelfRecordOn (2)
  and SelfPlayRecOff (0), the last reached on a retail disc only through
  QuakeEndSelfPlay, which nothing calls. HelpComputer_NewMessage (0x80021254)
  and HelpComputer_DoDisplay (0x80021524) both return at once while it is
  non-zero. So on the console, once the title has played a demo, no level's
  help computer raises anything for the rest of the power-on session. The
  client keeps the word (`pad_mode`) and gates both; `test_client_selfplay`
  checks a level's raise after a demo and without one.
- **The next unit's first level.** QENDMIS's exit sets NewMission and
  NextMission and no name; GameNewMission empties the name from 0x800AC670 and
  the unit's hub writes its fixed first level at `Default` (QMJAIL.C
  0x80023340 Jail2, QMPOWER.C 0x80023D2C Power1, QMGRAV.C 0x80024538 Command,
  QMBOSS.C 0x80024D40 Boss1). The port carried the last LOADMAP across the
  screen and, without one, went back to the front end. `client_unit_first_level`
  is the hub table now.
- **Sound RAM.** See the FORMATS note on the SPU budget: two sounds never fit
  (FRAGTOWE's last and SECURITY's), and a request for one plays from its slot's
  stale address or not at all. `q2_spu_ram` keeps sound RAM and the slot table
  across levels.

**The attract demos as a parity probe (5 November).** A recording replays the
console's pad against the port's simulation, so it stays in step only while
every tick matches. `tests/fixtures/lockstep_oracle.py` now runs the console's
own QuakeLoop over PAL BASE3's demo, natively, recording every `rand()` call
with its caller, player one, each creature's actor and edict, and the entity
box table, frame by frame. The port was compared against it until each
divergence was explained. The `rand()` stream, player one and every creature now
match through record frame 209, against 29 before; player one's path to 220.

What the comparison found, in the order the run reached it:

- the generator seed per level load, the first-tick all-areas rule and the
  door gate on the area flood;
- monster_start's one-frame deferral of the go routine;
- the Soldier's and Infantry's spawn-time walk draws;
- the teleport columns' 45 draws after the creatures;
- the trigger's held bit 24 and per-pellet spread;
- pain and death inside the damage function;
- corpses handled the next frame;
- the entity sweep after the creatures (`q2_sim_entities_late`);
- BLAST FORCE's boot value of 0 (the knockback the volley's gibs carry);
- the AI trace's start cells and its real entity sweep (`0x80053C58`, mask
  `0x810`, 286 inflation, the monster clips);
- step vectors rounded toward zero;
- turns writing only the target yaw;
- G_TouchTriggers' and `visible`'s pulls of the actor back over the edict;
- the 286 separation radius of players and creatures;
- the AI's `skill` cvar, a static record that always reads 0.

The oracle stubs SnapShotPadViolation (`0x80032DCC`). Without it
GameCheckPaused sees no pad and sets the menu word in frame 1, and every body
part's tumble is skipped.

*Frame 99, object slots, and after.* MoveModels walks the console's object
array (`0x800CBA28`, stride `0x300`) in slot order, and `0x8006C098` hands out
slots from a last-in, first-out stack at `0x800D4A28`, filled 0 to 47 by
`0x8006D0BC`. When the second Infantry gibs, five of its six gibs pop slots
12-8, above its own slot 5, and are moved that frame. The sixth takes slot 2,
which the Soldier's actor freed at frame 30, and waits a frame. The port now
mirrors the stack and its owners (`src/game/objslot.c`). The deal at load
matches the oracle's trace exactly: slots 0 and 1, then the four creatures in
2-5, then the two pickups in 6 and 7. Creatures think in slot order, with the
entity walk (`q2_entity_walk_to`) catching up to each.

Two timing faults surfaced past frame 99:
- **The AI clock** (`0x8007F2B4`, called from QuakeLoop at `0x80038EF8`)
  bumps level.framenum before player one's think. The port bumped it after,
  so the ledge Infantry missed the frame-98 shot at frame 100.
- **The active-area flood** runs before player one moves the doors. The port
  ran it after, so the far Soldier woke at 121 instead of 122.

Three more came after that:
- **The CREBATCH that releases Zone1bob** spawns at the top of the next
  frame (ProcessCreatureBatches, `0x80038F24`), not when the script selects it.
- **A creature's muzzle flash** stays lit, and draws its two random radii in
  the draw pass after the teleports, until its next think drops the bit
  (`0x8007EE20`).
- **The oracle itself** never reached the sound start's variation draws
  (`0x8007270C`), because its loader stubs the sample upload. It now makes
  them as a console with its samples loaded would.

*Frame 210 to 286.* Seven more faults, two of them in the oracle:
- **Spawn flag 4 is ambush.** monster_start rewrites it (`0x800619F0..0x80061A44`),
  so the second batch's flag-4 Soldier skipped ai_stand's idle roll.
- **`visible` tests no entity box** (`0x8005B950`): the console's Soldier saw
  player one through a door the port's could not see through.
- **The oracle's tempgoal was NULL.** Its loader never runs the boot's `main`
  (`0x80018D04`), which points ai_run's scratch goal at `0x800DDDCC`. The
  oracle now makes that store (`boot_globals`); before it, a pursuing creature
  seemed to skip SV_NewChaseDir, where the port, correctly, did not.
- **SquareRoot0** (`0x8008A7E8`) is a table root. It is what VectorLength,
  vectoangles and the separation pass call, and VectorNormalize (`0x8005C634`)
  mixes it with SquareRoot12. Exact roots put player one a unit off the console
  at frame 77 and a creature's pursuit detour on the wrong side at 217.
- **The item sweep** (`0x8002DC04`, doors, lifts, rotators) runs before
  MoveModels. Run after the player, the rising door held player one a frame
  longer, from 220.
- **A side face stops a mover one unit out** (`lo - 1`, `hi + 1` on X and Z in
  `0x80052C70`), which is where the console's player stands at the door (207).
- **The sighting spot and the crumbs** come from QuakeThinkGeneral on the AI
  clock, from the position before the frame's move (`entity+0x3C`,
  `0x8007E2C4..0x8007E3D4`). The port's crumbs were laid every tenth frame at
  the current position.

*Frame 287 to 378.* Five faults in the port and one in the oracle:
- **An unspawned creature has no body.** Its actor stayed in every hit list, so
  a Soldier's pellets struck it instead of the wall (287).
- **A gibbed creature's flash** stayed lit for the next draw (288).
- **The player's edict and body are two positions.** Creatures aim at the
  edict origin, refreshed on the AI tick before the player moves and by
  `visible`'s pull; the port aimed at the moved body (248).
- **A client's view height is a constant -250** (`0x8007E1B0`), 40 above the
  camera's standing eye the port used (248).
- **The knockback's self test is a byte compare** (`0x80057F38`): the
  attacker's last-attacker byte against the victim's index. A creature's byte
  is 0, so its hits shove player one with the self-damage force.
- **The oracle's level clock was frozen.** The VSync callback (`0x80019044`)
  advances it and the interpreter has none; a landing kick never decayed and
  tilted the view plane the bullet path projects onto. It now adds each
  recorded frame's fields.

*Frame 379, and player one through 407.* Two more port faults moved player one's
path from 255 to 407: a creature's muzzle is posed through the object matrix the
handler rebuilds after its think (so a turning Soldier fires from last frame's
facing), and the bullet's body sweep starts from the wall trace's own end, not one
rebuilt from its fraction.

*Frame 379 to 450: all of the recorded run.* Creature 9 (the second batch's
Soldier) chased player one a frame late because its activity gate
(`0x800578D8`) suspends it on the console at 292 and not in the port. The gate
asks whether the creature's area was drawn last frame (`0x800689C0`, stamped by
the SortData region test at `0x80065CC4`) and, if not, whether it is within 8192
of the view. The port's regions differed for two reasons:
- **A sealed door closes its SortData marker.** The marker test reads the node's
  runtime bit 15 (`0x80065D54..0x80065D60`), which a shut door sets on its
  portal as well as OBJDRAWOFF. The port tested OBJDRAWOFF alone, so areas 20
  and 30 got a rectangle behind a closed door.
- **The camera's row scales come from the view.** `0x80055DE4` scales row 0 by
  the view width over 320 and row 1 by the height over 240: ×1.6 and ×1.033 for
  PAL single player's 512×248. The port used ×1.5 and ×1, which moved areas 16
  and 35 a few pixels and counted area 16 as drawn.

With both, the region rectangles at frame 291 match the console's exactly. The
last fault was at 381: a pickup burst (`0x8005AB70`) draws its fifteen velocity
triples whatever the mesh, where the port drew three numbers per group.

The `rand()` stream and player one's path then matched the console's for all
450 frames of that run.

*Frame 451 to the end of the demo.* A longer run (620 frames) found five more
port faults:
- **The AI clock comes first** (`0x80038EF8`), before the item sweep and the
  batch spawn. The port advanced it after player one, so the third batch,
  spawned at 392 in a ticking frame, started its creatures' own clocks
  (edict+0x34, `0x8007ECC4..0x8007ED04`) one tick behind. At 469 a Soldier's
  FindTarget still heard the frame-240 noise that the console's had dropped.
- **The view plane's vertical is `sin(pitch)`.** The port negated it, so at 496
  five pellets were projected onto a plane tilted the wrong way (`0x80054BD4`).
  The first pellet's knockback came out (55, 7, 64) against the console's
  (-20, -25, 79).
- **The slide is measured from the trace's end** (`0x8004545C`, `lw v1,
  40(s0)` into the trace record at `0x800C8FE8`), not from the backed-off
  body. On a sloped floor the port came out a unit short (498).
- **`fire_hit` draws no blood** (`0x80061118`). At 518 the Infantry's smack
  drew 90 numbers in the port.
- **The machinegun's flash radii come after the round** (`0x8004C978`). The
  draw count was right, so the state compare could not see it; the values were
  swapped with the spread's.

With these, the `rand()` stream matches the console's for the whole BASE3 demo:
player one dies to the Soldier's shotgun at record frame 526 on both, and the
demo ends there. Two more faults put player one's path on the console's for
every frame as well:
- **`fire_hit` clears the ground normal** (`memset(object+0x60, 0, 6)` at
  `0x800613F0`), not the velocity. The port read +0x60 as the velocity and
  zeroed it. So after the Infantry's smack at 518, the airborne arm could not
  re-declare the floor and took the 20-unit probe (`0x80045CD0`), and the fall
  at 520 ran at half speed.
- **The player's own rounds sweep bodies to the world trace's end**, as the
  creatures' already did.

The port drew the player's death-animation pick at 526 (`0x8003CEEC`); the
console draws none in single player (see the three behaviours below).

*The other two demos (6 November).* The oracle now takes `--demo` and loads
JAIL2 or WASTE2 the way GameSelfPlay does, by pointing SelfPlayMapNamePntr
(gp+712) at the entry. WASTE2's load draws one number (a TIMER armed at
STARTLEV), so its compare starts one draw past the seed. Seven more port faults:
- **The start wrappers.** Berserk, Gunner, Arachner and Tank Commander spawns
  end in `walkmonster_start`, and with it the start-frame draw (`0x80061B2C`,
  which needs a move already set: the Gunner's stand comes first).
- **TIMER countdowns** subtract this frame's delta before the test
  (`0x8002739C`). The port's sweep ran a frame behind for a timer armed at load.
- **A player's body is 600 tall** (`object+0x96`). At 572 a round 299 above the
  origin passed over (WASTE2 frame 58).
- **M_CheckAttack traces bodies** (`0x8005D99C`, mask `0x0200001B`) and decides
  only when the trace ends on the enemy. A point trace's entity clip is
  `0x80053974`, not the box arm's inflated `0x80053C58` sweep.
- **The body list is live.** It holds the objects, so a player's body is where
  the player has just moved to.
- **First-frame activity.** Before the first draw every area's stamp equals the
  frame counter, so all creatures run frame 1 (JAIL2: phase 12 for all seven).

BASE3 and WASTE2 now match the console's `rand()` stream and player path to their
ends (record frames 526 and 211).

*JAIL2 from 200 to 322.* Four more:
- **The pitch enters the player's fire matrix and aim un-negated.** The object
  matrix at +704 is RotMatrix of +230 (measured rows at frame 198 for pitch
  -426); the muzzle (`q2_weapon_muzzle_origin`), the auto-aim search and its
  fallback all used the view's opposite sign, so a shot fired looking up went
  down.
- **The level clock is left on the last creature's clock.** `0x8007ED04` writes
  each thinking creature's clock into `level.framenum` and nothing restores it;
  the AI tick copies the global count (`0x800B29E0`, now `q2_level_tick`) back
  in. The player's noise is stamped with whatever it holds.
- **The head gib starts at the draw origin** (`+0xA4`, `0x8005A578`): the
  position lowered by 286 and raised by the model's bias.

JAIL2 now matches to frame 338 of its 891.

*Frame 322 to 338: projectiles as objects.* A thrown grenade is an OBJECT on the
console: `0x800CCF28` is slot 7 of the 48-record array (`0x800CBA28`, stride
`0x300`), taken from the same LIFO stack as creatures and gibs, and its toss
(`0x80046B98`) runs at that slot's turn in MoveModels. Grenades, hand grenades,
rockets and BFG balls now hold a slot (`q2_projectile.obj_slot1`, owner
`Q2_OBJ_PROJECTILE`), taken at launch and dealt again on load, and the sim runs
each at its slot in the walk (`q2_sim_entities_to`, one slot at a time with the
entities). Bolts stay in the missile sweep.

*Frame 338 to 376: the throw.* Grenade3's release (`0x8004A6AC..0x8004A770`) is
RotMatrix of the thrower's object angles (+230..+234) applied to (0, 2048,
charge), Y negated, and it happens in the held object's think a frame after the
view model crosses 411: at JAIL2 frame 322, angles (0, -179, -3) where the port
had thrown at 321 with no roll. The client now hands the release over a frame
late, and the grenade tosses in the same think as the throw.

*Frame 376 to 387.* Two more:
- **A client edict has no velocity.** Its +104..+112 read zero on every one of
  366 recorded JAIL2 frames, so GunnerFire's -0.2 x velocity lead is nothing
  against a player; the port led a strafe by 139 units and missed at 363.
- **Strafe and turn test the negative button first** in every style
  (`0x80019760`, `0x8001972C`); with L2 and R2 both held the console strafes
  left. The port tested the positive first and went right.

*Frame 387 to 423: the blast.* Grenade3's fuse is a countdown spent before
the state dispatch (`0x8004A3DC`), from the think in the frame it is primed, so
its deadline is one frame earlier than "the clock after the priming frame plus
the fuse". The Explosion model spawn (`0x8005A778`) draws a random yaw
(`0x8005A914`), and no grenade or rocket detonation arm calls a particle burst;
the port drew 90 numbers for one.

*Frame 423 to 721: no blood from a blast.* A grenade or rocket that touches
a body calls the damage function and nothing else (`0x80049FBC`, `0x8004A904`,
`0x8004AE14`), and the splash that follows the Explosion spawn (`0x80050810`)
has no blood call either. The port sprayed contact and splash blood, and parted
at 423. Only the BFG ball keeps its contact blood.

*Frame 721 to 752: the rail.* The Gladiator's rail puffed smoke on the wall
behind its beam. The rail function (`0x8004917C..0x8004999C`) calls DoDamage and
the trail's group spawner (`0x8003004C`) and draws no number; neither the puff
(`0x80048990`) nor a blood spawner is among its calls. Both rails now leave the
body and the wall alone, and keep the pane test along the beam.

*Frame 752 to the end: the bolt sweep.* The main loop runs the players
(`0x80033030`) and then the game frame, which calls MoveModels (`0x8006A4F0`),
the level effects (`0x80028BDC`), the cameras and only then ProcessMissiles
(`0x80048C88`, from `0x80039000`). A bolt fired on the trigger's second frame
therefore draws its trail in that frame, after the creatures and the teleport
columns. The client now holds the bolts out of the combat tick and moves every
bolt in flight after the level effects.

*The path: two pushes.* The `firekick` probe (`0x800613D4`) shows the
Gladiator's swing at frame 619 aiming its kick at the player object's abs box
(`0x8005CB00`, object+120), where this frame's move left it, while the range
test reads the edict origin from the last AI tick: (-99, 24, -110) against the
port's (-100, 24, -108). At 864 a rail hit the player from a contact a unit off
the console's, because the port rebuilt the beam's end from the trace fraction
where the console keeps the trace's own end (`0x80049264`).

JAIL2 now matches the console to its end, record frame 890: the `rand()`
stream and player one's position on every frame, as BASE3 and WASTE2 do.

*The US disc.* `lockstep_oracle.py --ntsc` loads SLUS_007.57 and sends every
address through the loader's PAL-to-US relocation; the hooks and probes keep
their PAL addresses, and the rand() callers are logged as PAL addresses. The
US recordings run at five ticks a field. WASTE2 (to record frame 179) and JAIL2
(to the player's death at 861) match the stream and the path. JAIL2 needed the
megahealth decay: `0x80037C20` takes a point once its deadline is strictly
past and re-arms one second out, after the pickup's five (`0x80036E58`); the
port re-armed five seconds out and was 11 points healthier by frame 860.

BASE3 parted from the path at frame 341, by one unit in X. Player one, stopped
against a wall, slid into a lowering door's Z face. The console's first sweep
(`0x80053C58`) stopped at (-14067, 4659, 3588), the port's at (-14067, 4664,
3588): the box test makes only the face's own axis relative to the mover
(`0x80053200`) and takes the other offsets from the raw move (`0x800531F0`),
where the port had subtracted the door's motion from the vertical delta for
every face.

All six attract demos, three on each disc, now match the console to their
ends: the `rand()` stream and player one's position on every frame.

*The three behaviours no demo reaches.*
- **The sighting record leaves a trigger volume.** QuakeThinkGeneral asks
  `0x80061024` for the first TrigBounds record flagged `0x10` (+0x22) whose box,
  grown by 573 sideways, 571 below and 573 above (`0x800556DC`, the pair at
  `0x800AEAFC`), holds the client's origin inclusively (`0x80055160`). When one
  does, `0x80060C94` tries the nearest untried X or Z face, one unit outside it,
  and keeps it if SecondaryCol lets the client through (`0x80044C44`) and the
  point is in no flagged volume itself; with every side refused the record
  stays on the client. The crumbs keep the raw origin (`0x8007E3A4..0x8007E400`).
  No demo stands in one, so the oracle called both console functions on 70
  points around BASE3's fourteen flagged volumes, and the port's answers match
  on all 70, the 23 moved spots included.
- **A pickup burst starts on the item's mesh.** `0x8005B6C0` hands the item to
  `0x8005AB70` in mode 0, which seeds each group at fifteen of its posed
  vertices (`0x8006CC44`). The burst event now carries the item's frame and
  angles, and the client poses it as the drawer does before spawning through
  the same mesh spawner the gib spray uses.
- **No death roll in single player.** The death request does reach the pick
  (`0x8003ADE8 -> 0x8003CE14`), but its moves (gp+17308/17316/17324) are bound
  only for a multiplayer body and read zero after a single-player load, as does
  the player's own move (object+736): the "already dying" arm takes it, with no
  `rand()` (`0x8003CEB0..0x8003CEE8`). A probe of the US JAIL2 run sees the call
  at record frame 862 and no draw in the sixty frames after.

## Symbol-census residue pass, 15 November

The census of 2 November was run again against the tree: of the NTSC
symbol table's 1,037 named functions, 200 were neither cited by a PAL
address inside them nor named anywhere in `src/`, `tools/`, `docs/` or
`tests/`. Each was read against its callers and classified; the memory-card,
allocator and debug-print files were discounted as before. Eight were
reachable gaps and are closed below; the rest are recorded here so they are
not re-read. Every claim was checked by disassembling the PAL executable
(`q2psx-inspect disasm`/`xrefs`), with the US address from `MAIN.SYM`.

**The InitMission family has now been read.** GameNewMission (0x8003F37C)
dispatches Mission 1..6 through 0x800AC8EC to
InitMissionBase/Jail/Power/Grav/Boss/Tribute and everything else to
InitMissionNull (0x8003F24C), which sets Mission = 1. Each init allocates the
unit block (44/208/48/192/280/4 bytes), installs the unit's mission-event
table at 0x800B2A48, PrintMissionDetails at 0x800B2AB0 and the unit's
LoadSaveHub at 0x800B2A68, zeroes 0x800B2A40 and calls hub(0). Without a
"Mission N" save block the hub clears the block, resets the help computer,
writes the fixed first level over an empty name, and seeds the three kill
counters at 0x800B2A7C/80/84 — 1/0/0, 2/1/0, 1/2/0, 0/0/0 and 0/1/0 for units
1..5 — which ProcessQuakeDeath (0x8007CE2C..0x8007CEA0) decrements by the dying
body's `flags & 0x600` and the modules read through interface
+0x94/+0x98/+0x9C. The port's population-tag death counts already carry these
seeds. The level lookups (0x8003FC70, 0x8007C860) have no fallback: an unknown
name is NULL, which LoadRelocateLevel refuses and InitialiseSingleGame turns
into Mission 0. SoundStopAllLoopingSamples (0x80073840) fires only when the SFX
slider changes, after killallsounds (0x80073C68) has already emptied the
channels at every pause entrance, so it stops nothing on a retail disc.
QuickRand (0x8006EAF4) has one caller, PSXB3ROCKS_GIRDF_M, which no map binds;
the one-stream model is unaffected. WriteOutRecordData's two callers gate on
the pad mode word being 2, which retail never writes. QuakeCameraLoading
(0x8006E300) zeroes a view and sets its flags to 6 under the loading screen;
MoveQuakeCamera overwrites both before anything draws. Not verified: no
LevelBin module was scanned for an import of the SoundSetVolume slot (+0x138),
and the second seed of unit 3 was not traced to a POWER consumer.

**The EVENT.C/QEVENT.C `_T` residues are constructors, not thinks.** Every
`PSX*_T` the census listed is the `fn_load` slot run by
`Event_TransferObjects` (0x80026DC0, from `ReadZoneFiles` at 0x8007C278):
eight are a length check or a bare `jr ra` (STRING, EXPLO, HELPCOMPUTER,
LOADMAP, CREBATCH, MISEVENT, SIMBUTTON), `INSECRET_T` (0x8002E5C8) is the
secrets-total increment after 0x8007C274 zeroes 0x800B29F8,
`SETWIBBLE_T`/`LASERWALL_T` restore one slot from the zone copy, and
`FLICKERINGLIGHT_T` (0x8002E648) restores the twelve origin bytes — which is
how the exec's `andi 1` on X (0x800287C8) becomes a per-zone switch: JAIL2
+0x694 is 0x5280 everywhere but ZONE1's 0x5281. The port lit that light from
COMMON's bytes in every zone and drew two numbers per run the console does
not; it is now gated (`q2_flklight_enabled`), and the second gate,
0x800689C0's per-viewport area stamp, is honoured through the ordering table's
area registry. `SIMROTEVENT2_T` (0x800283C0) differs from SIMROT's only in
installing `PrimarySimRot_PDH2` 0x8002F154, whose step is
`angle = (angle + speed) & 0xFFF` with no dt; BOSS2 is the only declarer
(record +0x2E0, speed 0x0400 on nodes 22 and 23), and the port ran it through
SIMROT's accumulator at four units a pulse. New rotator kind `Q2_ROT_STEP`,
pinned by `test_rotator`. `Event_GetNamedOffset` 0x8002DB7C (zero-first-word
terminator, three-word compare, 0 for not-found) and the Set/GetDisableNamed
pair reach the EXE only through the level-module interface filled at
0x800799D4-0x800799FC; the port's `q2_event_rt_disable_named` is equivalent on
both discs (no directory name carries bytes after its NUL). ONKEYDO's 30
masks are all ≤ 0x0800, OBJDRAWOFF's 0x80068818 hide-and-free is modelled, and
B3ROCKS/SIMBUTTON/OBJDRAWON/EXPLO/UNDERLAVA are declared by no map on either
disc. BIGGUN's two SETWIBBLE items carry node −1, an out-of-table
read-modify-write on the console that the port deliberately skips.

**Entity, dead-body and zone-store residues.** The weapon PreInits
(0x8004DD94..0x8004E874) register one bank sound each — the Hyperblaster's
two, `wep_hyprbf1a` and the wind-down `wep_hyprbd1a`, are its extra 156 bytes —
and the Machinegun's adds `SetRandomPitch(8, 0)`; the port's weapon table and
its pitch ranges carry all of it. PreInitWeaponExtras' fallback from
`wep_shotgr1b` to `wep_sshotr1b` (0x8004DC38) is never taken: every SNDVRAM
bank on both discs holds the first. The class table's hook columns are the
zone store: SaveCreatures (0x800569C8) calls `+0x1C` for every live object
slot, RememberMe (0x8007F8CC) forwards to `+0x18` with the cursor at 0x800B2A90
and kills the object; creatures store through GeneralRespawnStuffStore
(0x8007D318), pickups through 0x8005B4EC, dead bodies through
QuakeStoreInanimate (0x80059B08, which stores the death CLIP index and comes
back on that clip's last frame via LastFrameFromSequenceNum 0x8006DAB4),
fragments (class 48) are only killed (DestroyMe 0x8007F928). OnLeavingZone
first runs FinishDying (0x8007F630), which turns every dying creature
(edict+0x20 bits 22–23 == 2) into a class-47 body before the store.
MP_player_male (0x8003DE70) is the +0x24 spawn hook of the four player skins
and no spawn record names them. The edict allocator (FindFreeEdictT
0x8007DE94) is id's G_Spawn order: the lowest free index above maxclients, in
a 64-edict table; the port has no edict-slot model, and its one known consumer
is the stale BFG-beam owner already listed under the deviations.

**Collision residues (COLL.C).** FindBoxMoveSpace 0x80055378 is the player's
first-frame cell search whose return PrimaryQuakePlayer discards
(0x8003A30C); the port finds the cell at placement. ProcessSolidBoxs
0x80055480 was a real gap: it resets every entity box's swept envelope
(+0x18..+0x2F) to its live box and zeroes its displacement (+0x30..+0x35) at
the top of each QuakeLoop frame (0x80038F94), so the envelope the 0x80050CE0
gate reads is one frame deep, not the door's history; its +0x38 hook has no
writer on the disc. `q2_sim_solid_boxes_frame` is the reset, pinned by
`test_sim`. InVectBox 0x800551F4 is the 2-D owner-box test the grenades use to
stop ignoring their thrower (0x80049F34, 0x8004A87C) and is transcribed.
FindNewSpaceFromOld 0x80055020 gives every projectile its birth cell as the end
of a walk from its owner (0x8004A0E8, 0x8004A628, 0x8004B454); the port now
stores that cell rather than looking the formed point up, which for the
unclipped BFG ball and Grenade3 could be the cell beyond a wall.
ReCalcCollBox, GenVectBox, VectBoxOverlapsArea (a stub returning 0),
FreeWaterMoves, CalcCreCameraTarg (a stub), FreeMissile (reachable only from
outside the hull) and FindMaxMin (0x80070084, the min/max arm of 0x800544EC,
matched by `cylinder_interval`) need nothing. FindStartPosition 0x80078BC4
returns the "Reload Start" record 0x800C8CB4 by name, walks the 28-byte list at
[0x800B2A34] and hangs at the end unless the name is "Default" (0x800A335C) —
unreachable on retail, and it means every arena carries MultiSpawn0..7, so the
random start matches.

**Scene sorting, heavens and light reset residues.** The SORT.C residues
CheckDependancies (0x8004759C), GenerateDependancies (0x80047A14),
GenerateQuickDependancies (0x80047AF4) and GenerateLinearFromLinked
(0x80047B9C) are the dependency test, the two graph builders and the
32/128-entry flattening that gpu.c already transcribes under their US
addresses (0x80047598, 0x80047A10, 0x80047AF0, 0x80047B98); GetNextSortData is
a 20-byte bump allocation. The "heavens" are not a sky: DrawHeavens
(0x80077230) is the overlay camera the port runs, and its content call
DrawHeavenlyModels (0x8006AB8C) walks a pointer list (0x800D4AF4 ..
[0x800B2BA8]) whose end pointer is only ever reset (0x800705B0, 0x8007089C),
while DrawAnimGlobal's route onto the heavens list (0x8006DCCC, entity +0xF4 ≤
0) is unreachable from DrawModels, which skips those objects at 0x8006A754.
ResetModelLights_Many (0x80074398) restores a lit MapMod's GT4 colour bytes
(+4, +16, +28, +40, 52-byte stride, up to four instance streams) from the baked
table — the undo the port does not need because it rebuilds world quads from
baked colour each frame. AreaValid (0x8006898C) is a per-view frame stamp in
the 96×64-byte table at 0x800D8D78, stamped by AlterScreenClipping at
0x80065CC4 and by DrawWinScene for area 1, and every consumer (particles,
muzzle flashes, bolt bodies, 3-D lines, models, the sorter) is gated in the
port; ChooseSortArea (0x80068900) never picks the second area because
VectBoxOverlapsArea returns 0, so entity +0x9F is always zero.
ResetSceneValidates (0x800685C8) runs only when the 15-bit frame stamp wraps
(0x800780F4..0x80078108). The one gap was the shadow budget: FrameShadowPolys
(0x80078A64) hands DrawCreShadow (0x800784CC) sixteen packets per frame across
all viewports, now modelled in modeldraw.c and pinned by `test_shadow`. No
retail spawn reaches seventeen shadow-casting bodies in one frame (a
four-player MATRIX1 match peaks at 13), so the cap has no capture.

**Model-drawing residues.** The single-part pose GetTweenedSubModXYZ
(0x8006C374) with MYRotMatrixANIM (0x80055774) is `q2_model_pose_transition`'s
algorithm, transition arm included, driven from actor+0xB0 as
GetAbsoluteModelVert drives it (0x8006CD08); ScaleSVect (0x80070444) is
lighting.c's `dir * ((fc*fe + 2047) >> 11) >> 12`; ProcessPostDraw
(0x8006DF34) and QuakeCreaturePostDraw (0x8007F7C0) are the per-frame export-1
call `main.c` already makes for the blur trails and flash lights; PolyHasZeroZ
(0x800696E8) is `near_eye` in `q2_world_subdiv_request`. Two were real gaps
and are now closed. DrawModels' "opaque" split is the entity+0xFC fade:
anything but 4096 (0x8006A874) turns every face additive (PolyOpaqueSetup
0x8006DD68, code 0x3E, ABR 1) over a subtractive FT4 silhouette through
palette 73 (`[0x800E3FBE]`), coloured `(a*133, a*129, a*133) >> 12` by
FilterInOpaquePolys (0x8006A5E0) and spliced ahead of its GT4 by 0x800B1D94;
the port only dimmed the lighting. The scene fragment's surface binding
(GetLimitedPolyData 0x800683F8 → CopyFromGlobalTexture 0x80065138) puts the
broken surface's first MapMod polygon on every shard, and the same think
tumbles each piece by `((rand() & 0x7F) + 127) * 2` per axis with the
direction fixed by spin.x's parity (0x8006425C..0x8006431C) and spends its
lifetime against the frame delta (0x80064344..0x8006436C); the port drew the
Debris model's skin, held the spawn attitude and let pieces live to seven
impacts. `test_modelfade` and `test_effect` pin both. Left as written: the
uniform-clip point pose's Euler-versus-quaternion equivalence is asserted,
not measured; whether a corpse's dissolve sub-handlers (0x8005B6F4..0x8005B830)
write +0xFC was not traced; the fade's packet-pool exhaustion arm (0x8006A93C)
is not modelled.

**Sanitizers and analysers.** An MSVC AddressSanitizer client ran the whole PAL
disc headlessly (215 cases, every zone, save-load and gate crossings) and
seven long scenarios (BASE3/WASTE2 demos to 3000 frames, four-player DM,
BIGGUN's PLATFORM event, boot, new-game, JAIL2 restart) with no report; the
same build over the 76-test suite found two buffer over-reads, both in
test-only or key-lookup code (`q2_misevent_find`'s memcmp past a short key;
`test_effect`'s one-row velocity array), now fixed. clang-tidy (analyzer +
bugprone) over every source and MSVC `/analyze` over the non-client tree agreed
on one real defect, the uninitialised `class_seen` census in q2psx-inspect's
`verify`; the remaining reports were triaged to invariants the analysers
cannot see. A UBSan build of the non-client tree is clean across all 54 tests.
The clang `-Wall -Wextra -Wshadow -Wimplicit-fallthrough -Wstrict-prototypes
-Werror` build is clean for both trees after one fall-through annotation.

**Profiling.** gprof over the headless client (BASE3/WASTE2/JAIL2 3000 frames,
a four-player arena, boot) put 75–80 % of a gameplay frame in the software
rasteriser — the span loop, pixel write, texel sample and the texture-cache
model — with the draw-environment clear's per-pixel store a further 6 % and
gte_divide's portable clz loop 1–3 %; load is 0.1 s and I/O-bound, boot is
the STX film decode. The span loop, the clear and clz were reworked to do the
same arithmetic in a different order of evaluation; identity was shown by
byte comparison of 60 captured frames per build, a 371 000-primitive
differential fuzz against the previous rasteriser covering every primitive
kind and GPU option, an exhaustive clz check, and the test suite. No console
behaviour changed.

**Zone gates and what survives them.** The earlier reading that FinishedLoading
(0x8007C938) empties the object array on every zone load does not hold: its
only caller is LoadGameData (0x80070D64) under InitLevel/LoadLevel
(0x8007CA44), which ProcessGame reaches at 0x80018C90 for a level change, a
death, a restart or a restore, and InitCreFreeList's other caller (0x8006E0A4)
is the level screen. A zone gate runs MaybeLoadZoneName (0x80079178), which
parks LoadZone (0x8007901C) in the hook at 0x800B2D90; LoadZone runs
OnLeavingZone (0x80078D1C), ReloadLevelData (0x800793B8) and OnLoadZone
(0x80078E98), none of which frees the slots or the missile pool. What dies at
a gate is therefore exactly what SaveCreatures (0x800569C8) kills through the
class table's +0x1C hooks: creatures, pickups and dead bodies after storing
them (RememberMe 0x8007F8CC), fragments without (DestroyMe 0x8007F928 on row
36, class 48). A pickup with +0x44 bit 4 is refused by LoadStoreQuakePickup
(0x8005B500..0x8005B50C) and killed anyway — that bit is on every death drop
(0x80020B38, item 21 excepted; 0x80020D00 on landing unless OBJECTIVE) and on
every collected pickup. Before any of that, FinishDying (0x8007F630) converts
every creature still carrying deadflag 2 into a class-47 body, frame
untouched; the dead-body store keeps the clip of that frame
(QuakeStoreInanimate 0x80059B08 hands +0x100 to FindAnimSequenceNumFromFrame
0x8006DA3C) and RespawnQuakeDeadBody (0x8007D558) writes
LastFrameFromSequenceNum (0x8006DAB4) into the returning body's +0x100 at
0x8007D75C: the clip lengths through that clip summed, minus one, in the
tenths BodgeAnimData scaled them to — the clip's last tick. Measured on the
disc, every named death clip is three animation frames per AI frame and no
death clip is split across moves, so the returning body sits two animation
frames further into its clip than the one the player left; the port now poses
it there (`client_cre_pose_returned_body` writes the actor's animation cursor,
which the corpse handler 0x8007F71C never advances). A living creature is
stored by GeneralRespawnStuffStore (0x8007D318) as a 12- or 20-byte record —
class (+0xD2 & 0x3F), position with y+286, yaw >> 6 (0x8007D410), health >> 2
toward zero when it and every coordinate fit the short form (0x8007D334..
0x8007D3A4) else whole, the edict's nine spawn-flag bits (+0x1C >> 18) with
the record's 0x600 (+0xF2), and the target or, when it is zero, the +0x18 of
the class-114 corner at +0x88 (0x8007D454..0x8007D488), masked to eight bits
— and GeneralRespawnStuff (0x8007D158) decodes it into a spawn record for
SpawnGeneral (0x800565C4), a fresh spawn whose skill test on +0x14 (0x800,
0x1000, 0x2000) can never refuse it, writing the stored health before export
0 (0x8007E680) and again after it (0x8007D304). No move, enemy, deadline or
think survives. The port now captures a living creature as that record and
spawns it afresh on return (`q2_zone_history_creatures`,
`q2_zone_history_spawned`), applies FinishDying and the kill hooks at
departure (`q2_zone_leaving`) and never parks a dynamic object in an unloaded
zone; `test_client_zones` pins all of it and the harness's 21 gate crossings
pass.

**TELEPORT sequencing.** PSXTELEPORT (0x80028914) is not a one-frame move.
Its prologue ORs 0x10 into the running record's flags byte via gp+16936
(0x80028920..0x80028984), making the pad's record CAT_B whatever the author
wrote; it then reads the player's light intensity at +0xFC (0x80028988) and,
while non-zero, sets +0x98 bit 14 and returns (0x80028BA8..0x80028BB4).
PrimaryQuakePlayer clears bit 14 in its per-frame clear (0x8003A294, `addiu
-16385`), sees it re-asserted after the trigger dispatcher, sets bit 15 and
subtracts dt<<7 from the light, clamping at zero (0x8003A314..0x8003A358);
with bit 14 down and bit 15 up it adds dt<<5 until 4096 and drops bit 15
(0x8003A35C..0x8003A3AC). The light is the allocator's 4096 (0x8006C1B8), so
the pad is a fade to black over three PAL frames (four US), the move on the
next, and a ramp back over eleven (thirteen). PrimaryWeaponMovement copies
the field into the view model each frame (0x8004EE70), so the gun is what the
player sees fade. The two arms differ: same zone goes through SetupBoxDrop
with the player box words (0x800AE790 = 286/572, 0x800AE794 = −1/1024,
0x800AE89C = 286/600) and writes the angles (0, start+0x18, 0) — +0xE6 is the
angle SVECTOR, not the velocity; another zone writes +0x54 = start−(0,286,0),
calls ReCalcCollBox and leaves angles and velocity alone. The port now does
all of this (sim.c `q2_sim_teleport_touch`/`q2_sim_teleport_arrive`,
`player_light_tick`; events_rt `promote_cat_b`); `test_sim` pins the frame
counts for both discs. The light rides in the PLYR chunk's version-2 tail, so a
save taken mid-fade resumes the fade; a version-1 tail restores 4096. Not
covered: the cross-zone arm was run only by the unit test.

## Data-global census and parity items, 16 November

**The named data globals.** MAIN.SYM's data list (`syms <US cue> data`, in
SLES-01534's address space) holds 1,319 named globals once the linker section
markers and the 46 labels of the `_CODE` assembly block (0x800AED30..
0x800B26D0) are dropped: 435 data, 86 sdata, 573 sbss and 225 bss. The tree
cites 517 of them by name or by an address inside their extent. Of the 802
it does not, 154 are Psy-Q plumbing (SPU, CD, pad, memory card); 147 are
reached only as pointer words inside tables the port already reads from the
disc (the animation blocks behind `WeaponSequences`, the 80 palettes behind
`pallist0`, the particle ramps behind `ParticleColoursTable`, the laser, BFG
and parasite beam records); 130 have no reference anywhere in the image; and
371 are referenced directly, mostly renderer, allocator and sound-handle
state. Ninety-two were checked value by value against the executable.

Two values were wrong. `ShockPoint_ShotgunLittle`'s third word (0x8009D278)
is 0x00800000, a 128-tick rest that the port had as 8, so the shotgun's pump
pulsed 120 ticks early; `test_shock --disc` now compares all sixteen
ShockDataAvailable records (0x8009D4E0) and both envelopes of each against
the executable. The performance meter's ninth bar is 0x800AECBC (80 80 FF,
read at 0x800771CC), not bar six's magenta; that meter is debug-only, since
nothing writes `TimebarOn` (0x800B2A64). Two citations were wrong: the
ordering-table camera is PAL `CurrCamPos` 0x800B28B4 (0x800B2B24 is its US
address and, in PAL space, `SoundChaingunFire`), and PlayerNoise's
multiplayer test at 0x80062BF4 reads id's `deathmatch->value` (0x800AECFC
→ 0x800A3E94 + 20), not `LevelIsMultiPlayer` (0x800AEBCC). That cvar
record's value word has no writer, so T_Damage (0x80062854/70) and
PlayerNoise always see 0; the port's reading is equivalent because PSX
multiplayer is deathmatch only, and the remaining "deathmatch word" comments
on 0x800AEBCC (combat.h, entity.h, events_rt.h, sim.c, simcombat.c) name the
right behaviour under the wrong global.

Verdicts worth keeping: `QTimerIdentsPal`/`Ntsc` (0x800A3ECC/DC) give each
new edict a think phase that G_Spawn_NoCre's memset of the whole 324-byte
edict (0x8005F8B4) then clears, so every creature starts at phase 0 as the
port assumes. `pbRearLookup`/`pbQPanLookup` are reached only through DoMix
modes 3..6, and DefaultMix (0x800AEC28) is only ever 1 or 2. Display_Ammo's
blaster digit rectangle (0x8009C598 + 66) lands inside `MaxAmmo` with a height
of 0, which is why the blaster shows no counter. `CutOffDist` is 0x7FFFFFFF,
so DrawScene's distance gate never fires. Tables matched against the disc:
sin/cos, ratan, ArcCos, SQRT, TestCamera, the LensFlare styles,
pbStereoLookup, GEnv's display limits, bottomPoly, Armour_Types, MaxAmmo,
QPanel_PrevNext, the Armour_Fade/BCDNo/Gravity constants and the blur lists.
Unsettled: `tppalx`/`tppaly` (0x800A32C4/EC) place each 4bpp UI image's CLUT
for the loader at 0x8006901C, where the port takes UI palettes from
`pallist0`; no 4bpp UI image has yet been shown to draw with its own CLUT.

`q2psx-inspect xrefs` used to miss globals whose address is formed as
`addiu rX, gp, N` (`addiu v0, gp, 520` at 0x800348A0) and every field read
through that register; it now follows them, and over the 80 named sdata
globals between 0x800AE000 and 0x800B2FFF it finds references for seven it
used to report as unreferenced, and loses none.

**DrawModels' +0xF4 gate is equivalent.** DrawModels (0x8006A6E4) walks the
48 records of 768 bytes from 0x800CBA28 and skips one whose signed halfword
+0xF4 is <= 0 (`lh` 0x8006A74C, `blez` 0x8006A754). Every executable writer
keeps a live object with a model above zero: the allocator writes 1
(0x8006C1A0), the gun 1 (0x8004F750), the player 1 (0x8003B2AC); an explosion
keeps its 1 and runs on +0x100; a body part is reset to dt+1 and shrinks on
+0xFC (0x80059E20..0x80059E68, 0x8005B358); an item's timer becomes 2
(0x800597F8); a player corpse becomes 1 (0x8003E2E0); a fragment, a dissolving
corpse, Grenade2 and the rocket are freed in the think that would take them
to zero (0x80064368, 0x8005B428, 0x8004A054, 0x8004ADB0). The one exception,
a held Grenade3 in state 1, is hidden by its 0x80 part flags
(0x8004AB68..0x8004ABA0) until the state-2 setup clears them
(0x8004A548..0x8004A584). The relocated modules' +0xF4 accesses are all
`sw` to the edict's dodge slot.

**The muzzle is RotMatrix's.** QPlayerFireBlaster and its siblings rotate the
offset by the player's RotMatrix at object+0x2C0 (0x80089E38, built at
0x8003AB60 from +0xE6/+0xE8/+0xEA) through RotateS (0x8006FC1C): each row
times the Y-negated offset, `sra 12`, stored as a halfword
(0x8006FD14..0x8006FD2C) and read back with `lh` (0x8004C02C); the caller
adds X and Z and subtracts Y (0x8004C038, 0x8004C04C, 0x8004C06C). The port
used the view basis's transpose, which composes the same rotation but forms
Rx·Ry and then mixes the roll in with a second `>> 12`. Executing RotMatrix
and QPlayerFireBlaster from its entry to 0x8004C078 with the offset at
0x800AE9C4 rewritten in place (`generate_muzzle_reference.py`; every weapon's
offset, Grenade3's {80, -50, 200} and random ones, 1,536 cases, PAL and US
agreeing) put 186 port muzzles one unit off; `q2_weapon_muzzle_origin` now
builds RotMatrix (`q2_rotation_euler`) and runs RotateS's rows, and all 1,536
agree. The six attract-demo runs are byte-identical before and after.

**The body clip's bump list is not native** (reopening the 4 November
"measured" verdict). InitialiseBumpListFrame (0x8005525C) swaps two
32-entry pointer buffers each frame (cap at 0x8005526C), so every query reads
the PREVIOUS frame's appends. Appends come from NewTrueMove3d (0x80045990,
when a2 is non-zero and +0x10C bit 0x80000 is clear), 0x80039588, 0x8003E25C
and 0x8007F740. So a suspended creature (0x800578D8, out at 0x8007EC60), a
corpse on its detach frame (0x8007F098) and the tick loop's own move
(0x8007EE00, a2 = 0) append nothing, only the interpolation move (0x8007EFD0)
does; a gibbed corpse appends and frees itself (0x8007F740, 0x8007F764),
leaving a stale pointer on the next frame's list; and a player corpse appends
twice (0x8003E25C, QCre_Move at 0x8003E2B4). Natively the order is slot order
with the player in slot 0; the port's walk clip takes players first and then
creature-set index, which departs from slot order after CREBATCH holds, slot
reuse and Medic revives, and `hitscan_victims` puts the player last. The
order is observable: executing 0x800544EC on two-body segments both ways, 1,562
of 1,883 crossings land at a different point (by up to 17 units), 10 near-ties
pick a different body, and when the start lies inside both cylinders the last
in the list wins.

**Closed since: the list is the console's.** The sim keeps both halves: its tick
swaps them where ChrisInitEveryFrame does (0x800704D8, `sim_bodies_rebuild`),
capped at 32 (`q2_sim_bump_append`), and the read half becomes the body records
the walk clip separates against and gitrace sweeps, in the order appended, each
refreshed as its owner moves (`q2_sim_body_refresh`, the console's pointers). The
player appends at slot 0's turn through its move while +0x10C bit 0x80000 is
clear and through its corpse handler (`corpse_appends`); a creature appends at
its slot's turn when the tick reaches 0x8007EFD0's NewTrueMove3d or 0x8007F740
(`q2_cre_motion_world.appended`). The bullet, the rail, both lasers, the
mission laser and FindPlayerTarget take their candidates from the same list
(`q2_sim_bump_actors`), the creature rounds' player as a copy at its entity
origin, alive or dead, wherever it was appended. A smashed corpse's entry
outlives it: the slot mirror counts allocations (`q2_obj_slot_serial`), and an
entry whose record has not been handed out again is shot as the actor it was
freed as. JAIL2's attract run meets one: at record frame 261 two pellets of the
volley stop in the body gibbed the frame before, and the port, which bled only
when health was taken, drew none of the spray's 90 `rand()` values. The bullet
now bleeds whenever the sweep returns a body, as 0x80048980 calls 0x80048B64
with no test after DoDamage. `generate_bump_list_reference.py` executes
0x80055288, 0x8005525C and 0x800552B4 over 24 scripted frames (the cap, a
player's double append, empty frames) and 0x800544EC on 856 two-body crossings
in both orders on both discs; 246 land elsewhere and 111 stop in the other body
when the order flips, and `test_bumplist` matches every frame and every
crossing. All six attract demos still match the console's `rand()` stream and
player path to their ends. **Remaining:** what DoDamage does to a freed record
is not modelled (the copy takes the damage and is dropped), and an entry whose
slot was reallocated is dropped rather than read as the new object. The bolt
sweep (ProcessMissiles_Many 0x80047DB4), the BFG (0x80049C10, 0x8004BA88),
PointHit (0x80050884), CreCollideAsPointFunc (0x80046A84) and
CheckSolidBoxOkToMove (0x80051B78) read the same list natively and still take
the port's target lists.

**Also found, corrected later on 16 November.** Grenade3's held arm tests its
fuse only while the gun's position is 380 (0x8004A42C..0x8004A45C). The port
tested it every tick (`q2_sim_hand_grenade_update`), so in the roughly three
frames between letting go and the 411 crossing it blew an expired grenade up
in the hand, where the console throws it and it goes off one toss later. On a
held expiry the console sets s6 and re-runs the think at state 2 (release
point 0x8004A58C..0x8004A668, throw sound, ammo at 0x8004A7C0, toss
0x8004A8B8) before the fuse test at 0x8004A998, where the port detonated at the
attached hand. The update now reads the fuse only on a frame that ends at 380
(`cook_dt` is non-zero then and only then) and throws an expired grenade
through the ordinary release. Its first think in the walk tosses it and sets it
off, as for any thrown grenade. The view weapon's reset (0x8004AA1C) is
carried to that think and applied only when the fuse arm fires. An actor met
on the toss leaves through 0x8004A974, past the reset. The rail ring negates Y
after RotateS's `>> 12` (0x800496C4). `q2_fx_rail_trail` folded the negation
into its basis first, which gave floor(-x) where the console gives -floor(x),
one unit before the ring's `>> 2` and `>> 10`. It now takes the shooter's
RotMatrix and runs RotateS's rows before negating (`q2_fx_rail_ring`).
`generate_rail_reference.py` executes the ring loop
(0x80049678..0x80049758) on both discs, and `test_effect` matches all 7,680
vectors. The folded order got 7,111 of them wrong; 1,766 survive the `>> 2`,
110 change a stored offset and 5 a drift. 40-frame headless WASTE2 rail
captures are pixel-identical before and after on both discs.

**Found while correcting it, and corrected after.** The think's first lines
free a held grenade whose owner is dead: 0x8004A398 `lh v0, 264(s3)` reads the
owner's health, a non-positive value clears s3 (0x8004A3A0, 0x8004A3BC), and
with s3 clear any state but 3 reaches KillModel (0x8004A3D4 to 0x8004A96C,
0x8006D280) with no blast. The 16 November split-screen fix (`f196a4d`) had
let a corpse's grenade go off on its own fuse instead. `q2_sim_hand_grenade_dead`
now frees it with no blast on the corpse branch's first tick. The client also
drops a 411 throw still pending, so it cannot release the next life's first
grenade.

**And the throw's two outputs, swapped.** The 411 crossing is the held
think's, and it shakes the pad there (0x8004A4D0..0x8004A52C). The throw
sample is state 2's, the next think's (0x8004A798). The port had the sample on
the crossing (the view weapon's frame sound) and the shock on the release. The
crossing now raises the shock and the release plays the sample, as its own
request. The view-weapon driver fixture no longer has to excuse a throw sample
on the crossing frame.

**The zone-return creature fixtures.** The disc-backed `test_client_creatures`
still expected a same-zone rebuild to carry a living creature's pending motion,
a Jorg rider's pending launch and a Medic's enemy, the behaviour `d82c55d`
replaced with GeneralRespawnStuffStore's record; it failed 14 checks from that
commit on. Those three scenarios now assert the fresh spawn (position from
the motion's origin, yaw rounded down to 64, no impulse, no launch, no enemy)
and keep the cold-save halves, which still carry the full runtime. The rider
exists only from Jorg's death toss on (`jorg_toss_rider`, two ticks before
its launch), so a gate cannot respawn a hidden child as a visible boss while
Jorg lives.

**Closed later (bump-list completion, BFG firing, and residue checks).**
The remaining five bump-list readers now walk the same frame-swapped actor list
(`0x800B2B90..0x800B2B98`, swapped before mover checks via `q2_sim_bump_swap`
as `ChrisInitEveryFrame` does at `0x800704D8`): the bolt sweep
(`ProcessMissiles_Many` `0x80047DB4`), the BFG sweep (`0x8004BA88`),
`CreCollideAsPointFunc` (`0x80046A84`), the BFG beam search (`0x80049C10`,
which now also uses `proj_attacker` so single-player creature-fired BFG balls
can beam the player and keys timed beam targets on stable `body_id` values),
`PointHit` (`0x80050884`), and `CheckSolidBoxOkToMove` (`0x80051B78`, now
supporting all players and creatures with native rollback on block and 30-point
`Q2_MOD_CRUSH` damage).

Native BFG firing (`QPlayerFireBFG` `0x8004EB10`, `AnyoneFireBFG` `0x8004BE04`,
`PrimaryBFG` `0x8004B2B4`) is now implemented: `QPlayerFireBFG` spawns a hidden
state-1 `BFGBlast` entity with `SetShockData(..., 12, 4096, NULL)` without
spending ammo or playing `wep_bfg__f1y`; `PrimaryBFG` cancels silently if the
owner dies before launch, transitions from state 1 to state 2 when the view
weapon reaches frame 6, and on the next tick reveals the ball, computes the
muzzle from `0x800AE9AC` (`{75, 100, 300}`), runs the `0x80045088` hull check,
starts the `"Spin"` animation on the `BFGBlast` entity `s2` (correcting the
earlier note that read `s2` as the view weapon), plays `wep_bfg__f1y`, deducts
50 cells (unless infinite ammo is enabled), and writes the native view kick
(`pitch = -91`, random `roll`, `kick_time = level_time + 150`) before entering
state-3 flight on the same tick.

Four small open residues were also checked against PAL `SLES-01534`:
- **Corpse dissolve `+0xFC`:** `0x8005B39C` / `0x8005B444` do not write `+0xFC`;
  they spawn particle bursts (`0x8005B6F4..0x8005B830`), subtract `dt << 6` from
  `+0xF4`, and call `KillModel`. Only `0x8005B358` (player corpse fade, item
  pickup shrink, and gib/body-part fade) decrements `+0xFC` by `dt << 4`.
- **`tppalx`/`tppaly` (`0x800A32C4`/`0x800A32EC`):** `0x80078068..0x800780B8`
  packs the 20 entries into `0x800DDCDC`, which has zero readers in the
  executable (`q2psx-inspect xrefs`).
- **`SoundSetVolume` (`+0x138`):** scanning all 27 `LevelBin` modules (including
  `QFRONT`) shows zero modules importing `+0x138`.
- **Unit 3 second kill-counter seed (`+0x98`):** the only reader across
  `POWER1`/`POWER2`/`WASTE2..4` is `POWER1` `0x8010060C` (`MakeBlitzes`), whose
  named event does not exist on the disc.

## Limits

The audit remains open. Passing suites did not demonstrate full functional
parity: the follow-up above found the missing player-setup flow outside their
previous coverage. A script sweep or campaign route is not an exhaustive
playthrough of all possible state combinations. The selector review closes the
identified COMMAND, SECURITY and BOSS2 gaps but does not establish arbitrary
module execution. Static candidates are not proof of register values or branch
coverage. POWER1 and BIGGUN's secondary hook are now accounted for, and the
suspected COMMAND/POWER1 counter consumers proved inert. Shared acid/lava
sound dispatch and its bank fallback are now covered. The BOSS1 entrance branch
and BASE3/MAGDEMO's wall callback are covered as well. The shared ordinary
laser damage path and effect ordering are now checked; other registered frame
branches still need to be assessed
against their effects and persistent state. The 5 November LevelBin census
classified all 458 functions of the 25 distinct modules and closed the eight
with reachable effects the port did not run (ENTITY-AUDIT); a census is not
branch coverage, so this limit stands. Since 28 October the six attract demos
also match the console's own QuakeLoop frame for frame (4 November section).
That is integrated evidence for three single-player levels per disc, not an
exhaustive playthrough.
Signed damage now follows the measured native arithmetic, but no normal-play
negative-damage caller has been established. Native damage and its feedback
preserve the view-amplitude fields; the port no longer assigns guessed values.
The measured reader is retained without claiming that an exhaustive trace of
every possible writer in every module has been performed.
The creature and entity audits describe their native coverage.

Remaining fidelity/measurement work includes paired retail camera/state captures
(the lockstep oracle now supplies the console's own per-frame state, including
the view's position and angles, for the six attract demos, but no picture),
NTSC comparison captures, SPU key-on transitions, host output conversion and measured final audio amplitude,
hardware movie A/V phase, and GPU cycle/scanout timing. See the
[renderer](RENDERER-AUDIT.md) and [audio](AUDIO-AUDIT.md) audits. Physical controller
ergonomics, audible output and physical host-device switching remain hands-on checks.

### Player auto-aim follow-up, 28 October

`FindPlayerTarget` (`0x80039DDC`) now searches eleven elevation rays in native
order: zero, then alternating positive/negative offsets in steps of 512 through
2560, with a forward extent of 8192. Its initial projected-screen filter is
overwritten unconditionally by the full actor list. The implementation therefore
adds no visibility, health or damageability filter. Each ray uses the measured
actor query, followed by a PrimaryColl test to the clipped contact; solid-entity
collision is not part of this native visibility test. The first clear ray wins.
The SDK normalization and ratan2 results feed the firing direction and barrel
target. A miss retains the native half-first-ray direction and targets pitch zero.

Acquisition uses the previous published viewport position and cell, before the
current live player's movement/look input. Easing runs once per logic tick and
the display driver copies its result. All fire substeps retain that tick's aim;
grenade paths that use their separate throw matrix keep that native distinction.
Corpses skip acquisition/easing. The optional versioned PLYR tail preserves the
direction, target, partly eased barrel, viewport origin/cell and validity across
cold saves; older player records remain readable.

The fixture executes complete PAL/US search, rotation, actor-query and SDK math
instructions with synthetic actor/window inputs and explicit hull visibility.
All 256 cases per revision agree, including every elevation, camera index,
occlusion, null viewport, roll and rejected initial screen projections.
`test_combat` checks the exact target, direction, pitch and visibility arguments.
The client regression covers four owners, pre-input acquisition, a viewport
distinct from the current player position, retained fire direction, display-only
updates, target loss, corpse behavior and immediate firing after cold loading.
The disc-backed BASE1 capture changes the barrel from zero to -160 while leaving
the camera level. Both PAL and US pass. Evidence is under
`.agents/tmp/functional-parity/autoaim/`.

These comparisons do not establish whole-session actor-list ordering, posed hit
refinement, full weapon-driver scheduling or matched hardware picture output;
those remain in the corresponding rows below. (Later: the actor-list order was
measured on 4 November and the driver's write order matched on 5 November. The
pitch that feeds this search, its fallback and the muzzle had the wrong sign;
the error was found at JAIL2 record frame 198 and is corrected (4 November
section). The fixture above takes the pitch as an input, so it could not see
that.) The original before-run log also
contains five subsequently corrected test assertions that used floor shift for
negative bolt velocity; native bolt division truncates toward zero. The six
barrel-state failures are the actual integration control.

### Consolidated remaining work, 16 November

This supersedes the 28 October version of this table: each row now says what
the 29 October to 16 November work closed, with the section or commit, and what
genuinely remains.

This is the known remaining scope, not proof that undiscovered defects are
absent. A missing implementation, an unmeasured result and an archival format
question are different kinds of evidence; none is silently counted as complete.

| Area | Current limit | Evidence needed to close it |
| --- | --- | --- |
| Player-body / weapon scheduling | Body transitions, RNG use and draw-independent advancement have native fixtures. The view-weapon driver runs once per logic tick, and ATTACK follows its last-substep return, dry 2 included (29 October section). **Closed since:** the driver's write order, matched against 7,838 native driver calls over all eleven weapons and the grenade cook ("Driver write order, 5 November"; `63260d1`). Also closed: the dry pass's in-call auto-select with no 70-tick countdown (`client_vw_auto_select`, main.c), and a held grenade surviving a save (VWPN chunk version 2 carries `hand_live`, save.c). Grenade3 now releases a frame after the 411 crossing with the thrower's roll and spends its fuse on the console's frame (`d022fba`, `ad9ac1e`). A grenade primed in a dying hand runs its own think and fuse (`f196a4d`). Single-player death draws no pick (`b55c902`). Integrated live and death ordering and the RNG history match the console on all six attract demos to their ends (4 November section). **Closed later:** `QPlayerFireBFG` (`0x8004EB10`), `AnyoneFireBFG` (`0x8004BE04`), and `PrimaryBFG` (`0x8004B2B4`) — windup states 1/2, muzzle `{75, 100, 300}`, hull check (`0x80045088`), deferred 50-cell cost and `wep_bfg__f1y`, native `-91`/roll/`+150` view kick, and owner-death silent cancel (with `s2` confirmed as the `BFGBlast` entity rather than the view weapon). **Remaining:** the shotgun's +695 cock path in 0x80050454 is the client's `cock_pending` and is not executed against native. The driver fixture has synthetic banks, scripted fire answers and no hardware timing. The multiplayer death pick, which does draw `rand()`, is reached by no oracle run. | Execute the shotgun's +695 path natively. Compare a multiplayer death against an oracle or fixture run. |
| Projectile and other collision/toss details | Grenade bounce/owner lifetime, projectile actor queries, owner self-splash, cold-save cells and bolt flight/impact effects are corrected. Hitscan now uses the native query, with a single rail victim, immune shielding and entry-point blood. Knockback uses the entity origin, and gib rebounds use SDK arithmetic. GenMissileHitPlane now moves a client target's entry onto that player's own view plane before DoDamage, with the 32-bit wrap its numerator really has (31 October). The AI body clip's narrow phase has shared combat.c's transcription of 0x800544EC since `ff7795c`; the claim that it had not was stale. **Closed since (4 November section, `abb5f1c`):** the projectile arm's contact point. `bolt_contact_point` applies GenMissileHitPlane for a client with a view, nothing for a client without one (0x80047EAC), and LineIntersectCrePlane (0x800542A4) for a body with no client. The bolt fixture executes all of these on the disc's code, 276 cases per disc. DoNoise now runs on every bolt arm (0x80048608), and each arm reads the console's frame of view plane. The AI clip takes native list membership, and its ORDER was measured: reversing every 0x800544EC caller's candidate order changes none of 29,568 report values in the full PAL sweep. MoveModels' object-slot order is mirrored (`objslot.c`, `8586d7f`). Grenades, rockets and BFG balls move at their slot's turn (`7d4509e`), and bolts after the level effects (`db51c3a`). Projectiles take their birth cell from FindNewSpaceFromOld (15 November). **Closed 16 November and follow-up:** the walk clip, gitrace, every hitscan, autoaim, bolt sweep (`0x80047DB4`), BFG sweep (`0x8004BA88`), BFG beam search (`0x80049C10`), `CreCollideAsPointFunc` (`0x80046A84`), `PointHit` (`0x80050884`), and `CheckSolidBoxOkToMove` (`0x80051B78`) all read the single frame-swapped actor list (`0x800B2B90..0x800B2B98`, swapped ahead of movers as in `ChrisInitEveryFrame` `0x800704D8`). A smashed corpse stays on the next frame's list, the bullet bleeds on any body it stops in (`0x80048980`), creature-fired BFG beams now resolve the player in single player, and `CheckSolidBoxOkToMove` rolls back carried bodies and applies 30 crush damage when blocked. **Remaining:** the cached bolt hull marcher, posed-model contact refinement, body submission on the final hull-impact frame, simultaneous-sound ordering, what `DoDamage` does to a freed/reallocated bump-list record, and SDK inputs outside the signed-positive table domain. Exact list-order ties, which the sweep never produced, are unexercised. | Native sequence comparisons for the remaining presentation and sound paths; qualify the reachable numeric domains. |
| Shared gameplay randomness | **Closed:** the weapon, effect and entity streams and the multiplayer spawn tie-break are bound to one `rand()` state. It is seeded where InitLevel seeds it (0x80070E20..0x80070E34) and is not restored by a load. Draws made per display frame now run on the logic tick ("One random stream, 5 November"; `dcfc4d9`). All six attract demos, three per disc, match the console's `rand()` stream on every frame to their ends (4 November section; `09be4cf`, `42e2452`; RELEASING gate 1). FLKLIGHT's two extra draws per run outside JAIL2 zone 1 are gone (15 November). BIGGUN's glint stays private because its module seeds its own state (module+0x43B0). QuickRand's one caller is bound by no map (15 November). **Remaining:** the oracle covers three single-player levels per disc. Other levels, multiplayer, zone-gate and cold-save histories have no native stream comparison. Interactive multiplayer seeds from the host clock where the console reads its root counter, a signed-off deviation (RELEASING). Every single-player load seeds 13 on the console as in the port: the counter is read only when the multiplayer word 0x800AEBCC is set outside self-play (0x80070DF0..0x80070E30; `4ecf9b2`). | Oracle runs over further levels, gate crossings, cold saves and a multiplayer session. |
| Other explicit source deviations | Reviewed 29 October. The chime origin, knockback, BFG beam centring and drowning arms are corrected. Secret dedup, path-corner order, briefing-unit selection, actor effect areas and the muzzle's roll composition are equivalent or unreachable. The unit-five camera stays host policy. The BFG beam's endpoint freeze is corrected (31 October): ProcessSplurges' two pointers are a resolver the sim fills, so a live record's ends and area come off the ball and the body every pass. A model entity's geometric scale is carried and spent, so the gib dispatcher's fireball draws at half size. **Closed since:** the one-unit muzzle rounding, in two steps. Every player fire function negates the offset's Y around RotateS (0x8004C01C, 0x8004C04C), so the height rounds up in the port's frame (4 November section, "Closed later in the round"; `1e63c2e`); and the matrix is RotMatrix's own (0x80089E38) rather than the view basis's transpose, whose entries round differently and still moved the muzzle a unit in 186 of 1,536 natively executed cases (16 November, `generate_muzzle_reference.py`). **Remaining:** a beam whose owner the resolver can no longer find keeps its last ends, where native reads the recycled entity. The 15 November reading of FindFreeEdictT (0x8007DE94) shows that read depends on the edict allocator's reuse order (G_Spawn's lowest free index above maxclients). The port does not model edict slots; the object-slot stack it does model (`objslot.c`) is not what this read uses. The case and the unit-five camera are signed off as deviations (RELEASING). | An edict-slot model that reproduces G_Spawn's reuse, if the deviation is ever to be removed. |
| Creature hearing (player noise) | Corrected (Player noise section; `2db014d`): native noise entities, sources, saves and FindTarget's owner test. **Closed since:** a bolt raises DoNoise on every arm, including a body or door it strikes (4 November section). A noise is stamped with the clock the last thinking creature left (0x8007ED04), after the console's AI-clock order (oracle findings, 4 November section). Dropping a heard noise at a zone gate is now the console's own behaviour, not a port policy: GeneralRespawnStuffStore (0x8007D318) keeps no enemy for a living creature (15 November; `d82c55d`). The silencer and rebreather arms are unreachable in shipped data. **Remaining:** the 50-tick expiry reads the noise's health through a null object pointer (0x8005DE48). The port's zero health matches the expected kernel-RAM read, but no hardware trace confirms it. | A retail trace of that expiry, if the undefined read needs confirming. |
| Native mission and campaign behavior | Named handlers are implemented. **Closed since:** RESTART and RESUPPLY now restore the level-start copy of save memory (2 November section; `33df893`). The 5 November LevelBin census read all 458 functions in the 25 distinct modules. Its eight reachable gaps are implemented: the module briefings on JAIL2, JAIL3, SECURITY, BOSS1 and BOSS2, BASE2's drawbridge box, the QENDMIS uplink and self-play (ENTITY-AUDIT, 5 November; openquestions LevelBin follow-up). The next unit now starts at its hub's fixed first level (5 November). The InitMission family and its kill-counter seeds are read (15 November). FLKLIGHT's per-zone gate and SIMROT2's step handler are fixed (15 November; `ee19660`). **Closed later:** scanning all 27 LevelBin modules confirms zero import `SoundSetVolume` (`+0x138`), and the only reader of unit 3's second kill-counter seed (`+0x98`) is `POWER1` `MakeBlitzes` (`0x8010060C`), whose event is absent on disc. **Remaining:** the static LevelBin fallback still does not execute branches or track registers, and a census classifies functions; it does not cover their branches. Registered frame callbacks, trigger combinations and their persistent state are not exhaustively qualified. RESTART after a file load returning to the loaded game is a stated deviation (2 November). | Compare reachable native branches and state transitions across difficulties, zone returns, deaths, restarts and saves; extend regressions for each discrepancy. |
| Whole-game behavior | Creature callbacks, movement, weapons, menus and multiplayer have focused native/functional coverage; a scripted campaign route is not a complete retail playthrough. **Closed since:** matched native state and input traces now exist for the six attract demos. `rand()`, player one and every creature agree with the console's own QuakeLoop on every frame to each demo's end (`tests/fixtures/lockstep_oracle.py`, `--ntsc` for US; 4 November section). The three behaviours no demo reaches were checked against the console's functions (`b55c902`). The whole-disc `--quick` sweep passed 163 of 163 PAL cases (2 November). An AddressSanitizer client ran the whole PAL disc clean (15 November). **Remaining:** the demos are three single-player levels at the self-play loadout and skill 1. Boss combat, multiplayer, the other levels and movement edge cases have no matched trace. The cross-zone teleport arm has run only in its unit test (15 November). A cross-zone teleport by players 2 to 4 would carry player one's state; no arena pad does one (`f196a4d`). The magazine-demo arm and SelfRecordOn are unmodelled and unreachable on a retail disc. | Oracle or retail traces for the remaining interactions, including boss combat, multiplayer and movement edge cases. |
| PAL rendering | No paired retail scenes with matching camera, animation, lighting and RNG are available for current gameplay output. **Closed since:** every level's VRAM matches the console's own load, all 530 rectangles of 45 maps (`test_vram_native`; 4 November section, 5 November items; `5b55f99`). The camera build's row scales (0x80055DE4) and the SortData region rectangles match the oracle exactly at BASE3 frame 291 (4 November section). The display shows the 240 lines PutDispEnv programs (0.3.0; `6e9a190`). The fading-model ghost, textured shards and the sixteen-shadow budget are in (15 November). **Closed later:** corpse dissolve sub-handlers (`0x8005B39C`/`0x8005B444`) do not write `+0xFC` (only `0x8005B358` does), and `tppalx`/`tppaly`'s table at `0x800DDCDC` has zero executable readers. **Remaining:** no paired retail frame has been compared. The oracle records the view's position and angles but renders nothing. The one retail capture's darker gun arm is not texture data and is on the hardware list (5 November). The shadow cap has no capture, since no retail spawn reaches seventeen shadow-casting bodies. The fade's packet-pool exhaustion arm (0x8006A93C) is not modelled. | Compare matched native frames, including near-eye geometry, translucency, water and split-screen. The oracle's per-frame view state can pose a port capture against a retail capture of the same demo frame. |
| NTSC and other revisions | Selected US loader states now match independent native execution, and both PAL/US pass all-zone allocation coverage. **Closed since:** the three US attract demos match the console's `rand()` stream and player path to their ends (`09be4cf`, `42e2452`). `test_vram_native` matches every US level's VRAM (`5b55f99`). `test_client_audio` (0.3.0) and `check_split_screen.py` (`f196a4d`) pass on the US disc. **Remaining:** matched NTSC picture and audio captures are still missing. The film-sync timing check runs on PAL only; on US the NTSC cadence is checked by forcing 30 fps. No revision beyond SLES-01534 and SLUS-00757 is qualified. | Re-run behavior, picture, movie and audio acceptance against each supported build and qualify additional revisions separately. |
| GPU timing | Unchanged since 28 October: GPU duration, CPU/DMA contention and scanout racing the draw stream are unmodeled. | Establish shipped-game impact with packet/bus traces, then implement any required timing behavior. |
| GPU/GTE arithmetic coverage | Unchanged since 28 October: existing external golden vectors cover a subset of coordinates, windings, gradients and opcode modes. The 15 November rasteriser and clz rework was shown identical to the previous rasteriser: 60 frames compared byte for byte, 371,000 fuzzed primitives and an exhaustive clz check. That preserves the corpus's result but does not broaden it. | Broaden independent hardware acceptance data; do not derive expected values from the port. |
| Flat-polygon allocation | Unchanged since 28 October. The client uses native heap accounting for known layouts. All 82 selected PAL/US load phases match native mission dispatch and loader results, with separate coverage of all 102 direct-level selections. Multiplayer's erroneous Tribute allocation is removed; US four-player TIMS now receives the native 5,664 packets. All 115 zones pass on each disc. Unknown layouts or rejected accounting retain the provisional fallback. | Qualify arbitrary outer-state histories and recording allocations. Intermission retention and view counts are still supplied as fixture context; loader traces and all-zone coverage do not establish whole-session/hardware parity. See the renderer audit. |
| Final audio amplitude | Unchanged since 28 October: CD/main register values and gain units are fixed; the complete output chain lacks independent hardware measurements. | Measure final balance, clipping order and least-bit rounding with voices and CD mixed. |
| XA and output conversion | Unchanged since 28 October: the mixer now stays at 44,100 Hz with the CD's 25-tap interpolation; the XA predictor, filter rounding/start state and device conversion remain unqualified against hardware. | Compare the complete CD waveform and final device output against independent hardware measurements. |
| SPU transitions and coverage | Unchanged since 28 October: absolute key-on latency/phase/history, remaining fractional filter positions and general ADSR settings are not fully established. Two finite END/repeat captures are excluded from the steady-waveform suite. | Match independent transition captures, including those exclusions. The game-specific ADSR setting is `0000/0000`. |
| Reserved ADPCM shifts | Unchanged since 28 October: the shift-12-through-15 hardware capture does not match the fallback; all 2,475 PAL samples use valid shifts. | Match an independently verified model, without treating this unused PAL edge case as a current audible defect. |
| Movie synchronization | Unchanged since 28 October: software scheduling and fades work; initial hardware A/V phase, downstream device latency and long-run alignment are unmeasured. | Compare independent retail picture/audio captures and host output timing. |
| Host audio devices | Unchanged since 28 October: missing/failed streams now retry, with nonfatal initialization and silent movie-clock continuity. Open default-device migration is delegated to SDL; physical switching and real speaker latency remain unqualified. | Exercise actual unplug/replug and default-device switching, and measure audible latency. Automated failures and real SDL dummy-output recovery are covered in the audio audit. |
| Physical controllers | Automated tests cover synthetic events; physical ergonomics and rumble are not qualified. The lost-controller page (31 October; `acb2b9e`) and the split-screen pause ownership and lost-pad rescan (`f196a4d`) were added since. Both are tested only with synthetic SDL pads (`test_menu`, `test_client_menu --reinsert`, `test_client_split`). The port has no multi tap. | A specifically authorized hands-on session with the intended controllers. |
| Undefined native memory | Enemy-less Boss1 aim and the stand-on-entity branch can depend on uninitialized PS1 stack history. The port uses documented defined behavior; both are signed off (RELEASING). Found since: BIGGUN's two SETWIBBLE items carry node −1, an out-of-table read-modify-write on the console that the port deliberately skips (15 November). The noise expiry's null-pointer read is listed under creature hearing. | Full machine-history evidence if reproducing these invalid/undefined states is required; another actor-state formula cannot establish equivalence. |
| Historical reconstruction notes | **Closed:** no marker in `openquestions.md` is open (its 5 November status). The last eleven were settled from the consuming code or shown to have no reader on either disc. These include the scene residues #12a/#12b, the `Resources` fields #24, the remap values #22 (a debug readout's labels) and #2d's extents. The front-end residues #20e, #42 and #44 were settled the same day. **Remaining:** nothing open as a marker. The notebook's body text keeps historical claims that its status paragraphs supersede. | Count a functional defect only when a reachable behavioral effect is demonstrated. |

The table keeps the twenty-one areas of the 28 October version; none was
dropped. The historical-notes row has nothing left open and stays so that its
closure remains visible. The other twenty name what still remains. Of those,
the hardware- and capture-bound rows (rendering, NTSC, GPU timing and vectors,
the six audio rows and physical controllers) are the "qualifies after 1.0"
class in [RELEASING](RELEASING.md). It is an inventory of current evidence, not
an assertion that every undiscovered bug has been enumerated.

CHD/MDS input, perspective-correct rendering, multiple host mice and revival of
cut multiplayer modes are host extensions or intentionally unsupported features,
not missing behavior of the supported retail game. Host file containers, CRT,
bloom and adaptive presentation likewise have explicit divergence policies.
The owner's requested stronger pickup autoswitch is also deliberate; disabling
it restores the native blaster-only pickup switch.

The CD-DA item has been reclassified after executing both native music paths.
All 51 named playlists on each supported disc either select XA ids 2..21 or
stop; 1,170 starts across repeated loops never select negative-file ids 0/1.
Those reserved entries have zero duration, boot TOC setup does not change
them, and the exported `PlayThisXA` function does nothing. CD-DA PCM remains
unimplemented for modified tables or a different revision, but this is not an
identified missing soundtrack in the supported retail game. The PAL audio
track is all zeroes; the US track contains only signed PCM values -1, 0 and 1.
The comparison also fixed an implicit restart at a playlist's zero terminator;
native playback stops there. Both finite control lists failed before that fix,
while shipped nonempty lists already loop explicitly. The client now matches
native selection, channel, timer, cursor and termination results in 3,156 checks
per disc. See the [audio audit](AUDIO-AUDIT.md#cd-da-and-playlist-scope)
for the evidence and its limits.

## Unrelated housekeeping

The current Git inventory, rechecked during the 28 October audio-clock pass,
contains only the main checkout on `codex/functional-parity`. The six entries
listed below are no longer registered. This pass did not remove them;
`audio-clock/worktrees.json` records the empty secondary-worktree inventory.

Historical finding: these worktrees were clean with all commits already in
the current checkout (`a590ce9`). They were reported as removal candidates:

| Path | Branch |
| --- | --- |
| `E:\Repositories\Q2PSX-PC\.claude\worktrees\jovial-easley-421933` | detached at `816e874` |
| `E:\Repositories\Q2PSX-PC\.claude\worktrees\youthful-jennings-369181` | detached at `ac7d59d` |
| `E:\Repositories\Q2PSX-PC-fire` | `claude/creature-fire-secret-b8bfe1` |
| `E:\Repositories\Q2PSX-PC-mg` | `claude/mg-recoil-doors-c4e349` |
| `E:\Repositories\Q2PSX-PC-rail` | `claude/railgun-tank-7c31a2` |
| `C:\Users\djdac\AppData\Local\Temp\claude\E--Repositories-Q2PSX-PC\37c44139-0571-4fd4-a2c6-c44bd7b15f05\scratchpad\headwt` | detached at `d93b1fe` |

All six were rechecked on 27 October during the BOSS1 pass: clean, fully merged,
and with their latest commits dated 22 October. None is checked out on the
default branch. `boss1-entrance/worktrees.json` retains the check.
The LAB lift pass rechecked all six with the same results; its current record
is `lab-lifts/worktrees.json`. The broader native-lift pass confirmed the same
state in `native-lifts/worktrees.json`; the earthquake and laser-course passes
confirmed it again in `earthquakes/worktrees.json` and
`security-lasers/worktrees.json`. The orb/lift pass confirmed all six remain
clean and fully merged, with the same commit dates, in
`security-orb/worktrees.json`. Those removal recommendations are historical;
the current inventory above supersedes them.
The LAB/BOSS1 sweep pass rechecked the same six clean, fully merged checkouts;
`native-sweeps/worktrees.json` records their paths, branches and commit dates.
The lifecycle pass rechecked all six with the same result; its record is
`native-lifecycle/worktrees.json`.
The 28 October audio-gain pass again found all six clean and fully merged,
with no commits newer than 22 October; `audio-gain/worktrees.json` records
their current paths, branches and dates. They remain removal candidates,
and none was removed.

The orb/lift review also found PAL's `LiftRing1` / `ring` asset-name mismatch,
documented above. It remains an explicit source-data discrepancy; there is no
evidence for substituting the differently named node.

The damage pass removed its two converted raw PPM captures and superseded
`view-build.log` / `inspect-build.log` after verifying their absolute paths and
absence of links. The PNGs, failing controls and final build/test logs remain.

The save fixture defaults to Windows TEMP. The focused rerun redirected TEMP,
TMP and TMPDIR into the project task area. Automatic approval review blocked
deleting emptied test directories (reason: "blocked by policy"), including
`C:\Users\djdac\AppData\Local\Temp\q2psx_save_test`. Disposable files were
removed; selected PNGs and final logs were retained.

The BOSS1 pass completed the previously blocked file cleanup with explicit
paths after a manifest-driven request was rejected. It removed 24 converted
raw PPMs, one duplicate PNG, two crosshair-only POWER1 diagnostic PNGs, and
seven superseded logs across `unlocks/`, `selectors/`, `callbacks/`, `power1/`,
`burn-sounds/` and `boss1-entrance/`. Absolute targets and link-free ancestors
were checked before deletion; pixel comparisons verified every retained image.
The cleanup record is `boss1-entrance/cleanup-images.json`. Useful before/after
PNGs, failing controls, final build/test logs and unique sweep captures remain.

The laser-wall pass removed six converted raw PPMs after verifying their PNGs
contain identical pixels, plus one superseded build log. Automatic approval
review rejected removal of the four empty smoke-profile directories and their
parent under `.agents/tmp/functional-parity/laserwall/smoke-saves/` with reason
"blocked by policy". These empty directories remain; PNGs, disassembly, final
test logs and unique headless-sweep evidence are retained.

The ordinary-laser pass removed nine converted raw PPMs after checking their
absolute paths, link-free ancestors and identical retained PNG pixels. The
conversion record, current sweep evidence, disassembly, failing control and
final test/build/stage logs remain in `static-lasers/`.

The LAB lift pass removed 15 converted raw PPMs, 13 disposable regression saves
and its superseded census log after checking exact paths and link-free
ancestors. PNG pixel equality and the duplicate census rows were verified;
`lab-lifts/cleanup.json` lists the removed files. Current logs, both failing
controls, native disassembly and selected PNGs remain.

The broader native-lift pass removed 15 raw PPMs after verifying identical
retained PNG pixels, 13 disposable regression saves and its superseded census
probe. Exact absolute paths and link-free ancestors were checked first;
`native-lifts/cleanup.json` records all 29 removals. The failing control,
corrected census, final logs, disassembly and sweep evidence remain.

The laser-course pass removed 194 converted raw PPMs and 22 disposable disc-sweep
saves after checking the exact task-local paths and every ancestor for reparse
points. Identical PNG pixels, test logs and reports remain;
`security-lasers/cleanup.json` records all 216 removals.

The orb/lift pass removed 207 converted raw PPMs and 35 disposable regression
saves. Exact absolute paths and every ancestor were checked for reparse
points, and retained PNG pixels were compared before deletion.
`security-orb/cleanup.json` records all 242 removals; the before/after PNGs,
native disassembly, failing control and final build/test/stage evidence remain.

The LAB/BOSS1 sweep pass removed 210 converted raw PPMs, 35 disposable test
saves, one duplicate first-frame PNG, its temporary control-source backup and
the superseded control-build log. Every absolute target and ancestor was
checked for reparse points; retained PNG pixels and the restored production
source were verified. `native-sweeps/cleanup.json` records all 248 removals.
The original failing control, native disassembly, matching before/after PNGs
and final build/test/stage evidence remain.

The earthquake pass removed 16 converted raw PPMs, 13 disposable regression
saves and two superseded logs after checking exact paths, link-free ancestors
and identical retained PNG pixels. `earthquakes/cleanup.json` records all 31
removals. Before/after PNGs, native disassembly and final test/stage evidence
remain in that directory.

The lifecycle pass removed 237 converted raw PPMs, 35 disposable regression
saves and one duplicate corrected capture. Exact absolute targets and all
ancestors were checked for reparse points, and retained PNG pixels were
verified. `native-lifecycle/cleanup.json` records all 273 removals. Native
disassembly, the failing control, before/after PNGs and final logs remain.
