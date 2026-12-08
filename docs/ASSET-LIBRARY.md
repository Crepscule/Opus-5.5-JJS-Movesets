# Asset library

[`tools/library.py`](../tools/library.py) holds the Roblox audio and mesh IDs the movesets use. They come from the references supplied by the repo owner:

- G_Thunderstorm's Skill Builder SFX Library and VFX/Mesh Library
- bigBubba7811's JJBA sound design (hand swipe, gunshot punches, Aerosmith)

IDs are used exactly as supplied. None were checked against Roblox, and a creator can take an audio asset down at any time. If a sound is silent in-game, replace that ID in `library.py` and rebuild.

## SFX categories
`punch_barrage`, `swings_cloth`, `shockwaves`, `strong_punches`, `m1_punches`, `metal`, `bone`, `ice`, `speed`, `bass`, `fire`, `lightning`, `blood`, `debris`, `blasts`, `slashes`, `unsheath`, `stabs`, `clashes`, `quickdraw`, `hand_swipe`, `gunshot_punch`, `aerosmith`.

## Mesh categories
`impact`, `impact_extra` (three IDs that may be decals, not meshes), `explosions`, `wind_swings`, `spinning`, plus the two sphere meshes `SPHERE` and `INSIDE_OUT_SPHERE`. A mesh effect is a `VISUAL` node with `EFFECT: "Mesh"` and the mesh ID in `AMOUNT`.

## What the reference packs use

`references/SUMMARY.md` counts the effects in 30 other builders' codes. Across them the
effect diet is narrow, and every pack leans on meshes:

| Effect | Counts seen | Used here for |
|---|---|---|
| `Mesh` | 381, 195, 155, 113, 99, 76, 73, 56 | trails, the Persona, impacts, explosions |
| `Clash` | 123, 65, 54, 21, 14 | contact light on a hit |
| `Glow` | 72, 51, 37, 18, 13 | the quick per-hit flare |
| `Melee Trail` | 47, 42, 32, 14, 12, 10, 6 | the plate over a sword swing |
| `Mass Hit` | 40, 14, 5 | the weight behind a heavy hit |
| `Field of View` | 55, 41, 22, 29 | camera pull on supers only |
| `Screen Color` | 53, 51, 47, 25, 5 | screen wash on supers only |
| `Wind Expand` | 126, 46, 23 | the air a swing leaves behind |
| `Wind Ring` | 15, 2 | the ring a strong hit pushes out |
| `Billboard` | 216, 54, 39, 34, 15, 13 | flat plates: a figure, a mask, a symbol |
| `Weak Lightning` | 49, 4 | lightning arcs |
| `Whirl Slash`, `Dismantle`, `Cleave` | 122, 76, 38 | circular and cutting slashes |

Two habits follow from those numbers. An M1 code is a `Glow` plus a `Melee Trail` per hit and
a `Wind Ring` on the last one, and a combat pack keeps `Screen Color` and `Field of View`
for its supers. That is the recipe `tools/movesets/common.py` now builds: `glow()`,
`melee_trail()`, `clash()`, `mass_hit()`, `wind_expand()`, `wind_ring()`, `whirl()`,
`fov()` and `billboard()`.

## How the movesets use them
- Every M1 plays a swing plus cloth sound, a Melee Trail mesh with a Glow on top, and on a
  confirmed hit its own sound, a Clash, a Mass Hit and the awakening gauge.
- A Persona action opens with the right summon (a card for Yu and Ren, the Evoker for
  Makoto) and the Persona itself is a figure of Visual blocks: a coat, a masked head,
  shoulders, a spear and the lightning around it, each part a fixed offset that lifts by
  `ALT POSITION`.
- Projectiles play a cast sound, carry a glued visual and, through a branch, land their
  Clash, Mass Hit, sparks and ring at the projectile rather than at the caster.
- Heavy moves add a Wind Expand or a Wind Ring; only supers add `Field of View` and
  `Screen Color`, so the screen does not wash on every hit.
- Awakenings add a quiet `bass` hit, the figure and a light pull of the camera.
- Every sound is scaled by `GAIN` (0.4) in `snd()`, because the library runs loud and the
  reference packs stack several sounds at once.
- `pick()` is deterministic, so a rebuild gives the same code unless the generators change.

## Not yet used
`punch_barrage`, `m1_punches`, `aerosmith`, `hand_swipe` and the `impact_extra` IDs are
loaded for later characters.
