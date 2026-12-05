# Reference packs

Other builders' moveset codes, kept for analysis rather than copied. Save one pack per
file here as `<author>-<name>.txt`, holding the whole `KLUv/...` string and nothing else
(no heading, no backticks).

Then open **Actions → Decode reference packs → Run workflow**. It writes:

- `references/decoded/<name>.json` — the pack with every `DATA` string parsed, so the
  nodes, branches and properties are readable.
- `references/SUMMARY.md` — what each pack is made of: entry kinds, animation IDs, effects
  and colours, sound IDs, skill names, keys, cooldowns and props.

Nothing in this folder is used by `tools/build.py`; the packs stay their authors' work.
