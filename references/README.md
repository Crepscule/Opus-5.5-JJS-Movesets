# Reference packs

Other builders' moveset codes, kept for analysis rather than copied. Save one pack per
file here as `<author>-<name>.txt`. A file can hold a single `KLUv/...` code or a whole
compilation: every code is decoded on its own and named by the heading above it.

Pushing a `.txt` file here runs **Decode reference packs** automatically. To run it by hand,
open **Actions → Decode reference packs → Run workflow**. It writes:

- `references/decoded/<pack>.json`: every code in the pack with its `DATA` strings parsed,
  so the nodes, branches and properties are readable.
- `references/SUMMARY.md`: what each code is made of: entry kinds, animation IDs, effects,
  sound IDs, skill names, keys, cooldowns and props.

Nothing in this folder is used by `tools/build.py`; the packs stay their authors' work.
