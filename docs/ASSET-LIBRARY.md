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
- Every M1 plays a swing plus cloth sound, a wind-swing mesh trail and, on a confirmed hit,
  its own impact sound, sparks and awakening gauge.
- A Persona action opens with the right summon (a card for Yu and Ren, the Evoker for
  Makoto) and the Persona itself is a column, a turning silhouette mesh and drifting sparks.
- Projectiles play a cast sound, carry a glued visual and, through a branch, a sound and a
  light burst at the point of impact instead of at the caster.
- Big moves show a ground ring warning first, then fire expanding spheres, an explosion mesh
  and a blast sound for each wave.
- Awakenings add a `bass` hit and an inside-out sphere around the user.
- `pick()` is deterministic, so a rebuild gives the same code unless the generators change.

## Not yet used
`punch_barrage`, `m1_punches`, `aerosmith`, `hand_swipe` and the `impact_extra` IDs are
loaded for later characters.
