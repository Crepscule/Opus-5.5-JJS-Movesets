# JJS code format

A JJS moveset/character code is **JSON -> Zstandard -> Base64**. No encryption, no signature. Every real code starts with `KLUv/`, which is the base64 of the zstd frame magic bytes.

Source: the community library [FormunaGit/libjjs](https://github.com/FormunaGit/libjjs) (MIT) and the [Fandom Skill Builder page](https://jujutsu-shenanigans.fandom.com/wiki/Build_Mode/Skill_Builder). Both agree.

```python
import base64, json, zstandard
raw  = zstandard.ZstdDecompressor().decompressobj().decompress(base64.b64decode(code + "=="))
data = json.loads(raw)                       # decode

code = base64.b64encode(zstandard.ZstdCompressor(level=3).compress(
           json.dumps(data, separators=(",", ":")).encode())).decode()   # encode
```

Padding is sometimes dropped by in-game exports, so add `==` when decoding. Compression level does not matter.

## Structure

The top level is a bare array of skill objects.

| Field | Meaning |
|---|---|
| `NAME` | Display name |
| `K_NAME` | `SKILL` (slots 1-4), `SPECIAL` (R), `MELEE` (M1 entries), `CHASE` (dash), `AWAKENING` (G) |
| `KEY` | Slot 1-4 for `SKILL` |
| `COOLDOWN` | Seconds (`SKILL`, `SPECIAL`, `CHASE`) |
| `DURATION`, `DELAY` | `AWAKENING` only |
| `TOOL TIP` | Tooltip text |
| `DATA` | A JSON **string** (not an object) holding the timeline |

`DATA` decodes to `{"Line": [...nodes], "Prop": {...}, "Req": [...conditions], "Branch": {name: {"Line": [...], "Req": []}}}`.

### Properties (`Prop`)
`DMG`, `KNOCK`, `INV`, `REP`, `REP2`, `AWK` (hide when awakened), `AWK2` (hide until awakened), `KEEP`, `USE`, `USEONDEATH`, `NOSTUN`, `NOCANCEL`, `VAR`.

### Conditions (`Req`)
`AIR`, `JUMP`, `AIM`, `ULT`, `BAR` (+`AMOUNT`), `DUR`, `HP` (+`AMOUNT`), `DOMAIN`, `HOLD`; each takes `FLIP` to invert.

### Nodes (`K_NAME`)
`WAIT`, `SKILL`, `SPECIAL`, `ANIM`, `SFX`, `VELO`, `CONNECT`, `HITBOX`, `BRANCH`, `VISUAL`, `GRAB`, `PROJECTILE`, `COUNTER`, `TAG`, `STATE`, `TELEPORT`, `ULTGIB`, `HPGIB`, `EVGIB`, `HITCNCL`, `SETCD`, `LOOP`.

Vectors are strings like `"0, 0, 4"`. Attack types: `Melee`, `Bullet`, `Explosion`, `Swarm`, `Domain`. Animations are `[family, index]` pairs (for example Cursed Partners melee is family 13, Salaryman is 17); the full table is in libjjs `types.py`.

### What a code does not contain
No base character and no account data. You choose the base when importing.

## This repo's implementation
[`tools/jjs.py`](../tools/jjs.py) builds nodes with every field present (the game tolerates trimmed defaults, but full nodes are safer), validates branch references and `VISUAL` effect names, and round-trips each code in `tools/build.py` before writing it.
