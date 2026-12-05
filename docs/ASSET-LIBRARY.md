# Asset library

[`tools/library.py`](../tools/library.py) holds the Roblox audio and mesh IDs the movesets use. They come from the references supplied by the repo owner:

- G_Thunderstorm's Skill Builder SFX Library and VFX/Mesh Library
- bigBubba7811's JJBA sound design (hand swipe, gunshot punches, Aerosmith)

IDs are used exactly as supplied. None were checked against Roblox, and a creator can take an audio asset down at any time. If a sound is silent in-game, replace that ID in `library.py` and rebuild.

## SFX categories
`punch_barrage`, `swings_cloth`, `shockwaves`, `strong_punches`, `m1_punches`, `metal`, `bone`, `ice`, `speed`, `bass`, `fire`, `lightning`, `blood`, `debris`, `blasts`, `slashes`, `unsheath`, `stabs`, `clashes`, `quickdraw`, `hand_swipe`, `gunshot_punch`, `aerosmith`.

## Mesh categories
`impact`, `impact_extra` (three IDs that may be decals, not meshes), `explosions`, `wind_swings`, `spinning`, plus the two sphere meshes `SPHERE` and `INSIDE_OUT_SPHERE`. A mesh effect is a `VISUAL` node with `EFFECT: "Mesh"` and the mesh ID in `AMOUNT`.

## How the movesets use them
- Every M1 plays a `slashes` or `swings_cloth` swing, a wind-swing mesh trail and a hit sound.
- Projectiles play a cast sound and, through a branch, an impact sound plus a sphere burst at the point of impact.
- Big moves show a ground ring warning first, then fire expanding spheres with a blast sound for each wave.
- Awakenings add a `bass` hit and an inside-out sphere around the user.
- `pick()` is deterministic, so a rebuild gives the same code unless the generators change.

## Not yet used
`fire`, `blood`, `bone`, `punch_barrage`, `m1_punches`, `aerosmith`, `hand_swipe`, `explosions`, `spinning` and `impact` meshes are loaded for later characters.
