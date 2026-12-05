# Research: JJS moveset codes

Collected with a web inspector and by reading the libjjs source. Only what was actually seen is stated as fact.

## Format
Zstd-compressed JSON, base64 encoded, always beginning `KLUv/`. Details: [JJS-CODE-FORMAT.md](JJS-CODE-FORMAT.md).

## Where open codes live

| Source | Notes |
|---|---|
| [jjsbuilder.com/moveset-codes](https://jjsbuilder.com/moveset-codes/) | Largest browsable index: 267 listings at time of research, each with an import code and Copy button, sortable, filterable by [character](https://jjsbuilder.com/characters/) and [base](https://jjsbuilder.com/bases/). Says its imports are structure-checked, not game-tested. |
| [Fandom: Skill Builder](https://jujutsu-shenanigans.fandom.com/wiki/Build_Mode/Skill_Builder) | Full node, condition and property reference, with a few inline sample codes. |
| [r/JujutsuShenanigans](https://www.reddit.com/r/JujutsuShenanigans/) | Flair "Custom movesets". Example: [base M1 code](https://www.reddit.com/r/JujutsuShenanigans/comments/1r2qgo8/base_custom_moveset_code_for_the_people_that_dont/). |
| [r/JJSSkillBuilder](https://www.reddit.com/r/JJSSkillBuilder/) | Builder-focused; includes a decode/encode walkthrough. |
| [r/JJSCharacterCodes](https://www.reddit.com/r/JJSCharacterCodes/) | Code-only subreddit. |
| YouTube and TikTok | Most creators put codes in descriptions or captions. |
| Discord | Main server <https://discord.com/invite/jujutsushenanigans>; builders' community <https://discord.gg/fApRMgtgrb>. |
| [github.com/FormunaGit/libjjs](https://github.com/FormunaGit/libjjs) | Python library for writing codes. No code collection exists on GitHub or Pastebin that the search turned up. |

Editors that decode and re-encode codes: [jjsskillbuilder.com](https://jjsskillbuilder.com/), [shenanigeditor.com](https://shenanigeditor.com/), [jjsbuilder.com/editor](https://jjsbuilder.com/editor/). The last two sites timed out during research, so their features are from search snippets only.

## Persona
No public Persona moveset code was found. A TikTok by @chedrrs shows a Joker (Persona 5) moveset but does not publish the code. That is the gap this repo fills.

## Available bases (16)
Vessel, Ten Shadows, Honored One, Projection Sorcery, Blood Manipulator, Restless Gambler, Any, Heian Sukuna, Perfection, True Cannon, Switcher, Cursed Partners, Mahoraga, Head of the Hei, Defense Attorney, Choso.

## Not verified
- No code here or elsewhere was run in-game.
- A decode was not executed during research; the structure is from libjjs and community walkthroughs, which agree.
- Credit and licensing of third-party codes is up to their authors, so none are copied into this repo.
