# Research: JJS moveset codes

Collected with a web inspector and by reading the libjjs source. Only what was actually seen
is stated as fact.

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
| Discord | Main server <https://discord.com/invite/jujutsushenanigans>; builders' community <https://discord.gg/fapRMgtgrb>. |
| [github.com/FormunaGit/libjjs](https://github.com/FormunaGit/libjjs) | Python library for writing codes. No code collection exists on GitHub or Pastebin that the search turned up. |

Editors that decode and re-encode codes: [jjsskillbuilder.com](https://jjsskillbuilder.com/), [shenanigeditor.com](https://shenanigeditor.com/), [jjsbuilder.com/editor](https://jjsbuilder.com/editor/). The last two sites timed out during research, so their features are from search snippets only.

## Persona
No public Persona moveset code was found. A TikTok by @chedrrs shows a Joker (Persona 5) moveset but does not publish the code. That is the gap this repo fills.

The obvious way to learn from other builders is the reference packs the repo owner pasted
into chat (twenty-two of them, all beginning `KLUv/`, credited to Gio_superstar,
G_Thunderstorm and bigBubba7811). They are not in this repo, so they could not be decoded:
this environment cannot run Python. Saving them as text files under `references/` would let
the build action decode them and commit a readable dump.

## Source movesets used for the kits

Three published movesets were read move by move; the full comparison is in
[MOVESET-ANALYSIS.md](MOVESET-ANALYSIS.md).

| Character | Source moveset | What was taken |
|---|---|---|
| Yu Narukami | [Dustloop: P4AU/Yu Narukami](https://www.dustloop.com/w/P4AU/Yu_Narukami) | Zio (full-screen bolt; D version short range, dash-cancellable), Swift Strike (low slide with Izanagi, low-profiles), Raging Lion (diving overhead, feint version), Heroic Bravery (236A vertical slash, 236B command grab), Lightning Flash (dashing thrust super), Ziodyne (34-hit sweep), Cross Slash (electrified slash then Izanagi's spear slam), Myriad Truths (katana into the floor, column of light, instant kill). 5AAA is the M1 launcher and 2B is the anti-air. |
| Ren Amamiya | [SmashWiki: Joker (SSBU)](https://www.ssbwiki.com/Joker_(SSBU)) | Knife three-hit string, dash attack (roundhouse into spinning side kick), Gun (fast shots, hold to fire), Eiha (curse that keeps burning), Grappling Hook (tether that catches and starts combos), Wings of Rebellion (no hitbox, long invincibility), Rebel's Guard (fills the Rebellion Gauge), Tetrakarn / Makarakarn, All-Out Attack. Arsene as the install, replacing each special with its Arsene version. |
| Makoto Yuki | [Theurgy](https://megamitensei.fandom.com/wiki/Theurgy), [Orpheus](https://megamitensei.fandom.com/wiki/Orpheus), [Izanagi](https://megamitensei.fandom.com/wiki/Izanagi), earlier [Makoto Yuki](https://megamitensei.fandom.com/wiki/Makoto_Yuki) | Evoker summon (gun-like device at the temple), Orpheus as the first Persona, Cadenza (Orpheus + Apsaras: heal, accuracy/evasion), Armageddon (Helel + Satan: ultimate Almighty to all foes), Thanatos bursting out of Orpheus' head, Messiah as the fusion of the two, the Theurgy gauge filling from melee and Persona skills. |

Cross-check from the same pages: Izanagi is Yu's initial Persona (Fool) and in P4A it knows
Swift Strike, Ziodyne and Cross Slash, which is why those are the Persona's own moves here
rather than Yu's.

## What each source game gives a JJS moveset

| Source mechanic | JJS node or slot | Used by |
|---|---|---|
| Low-hitting slide, low-profile hurtbox | low `HITBOX` position with `VELO` | Yu (Swift Strike) |
| Overhead | high `HITBOX` landing from a leap | Yu (Raging Lion) |
| Command grab | `HITBOX` with `BLOCKABLE: false` | Yu (Heroic Bravery) |
| Projectile with its own impact branch | `PROJECTILE` plus `branch` and `impact()` | Yu (Zio), Ren (Eiha), Makoto (Agi) |
| Counter and reflector | `COUNTER` with `ATTACK TYPE2` | Ren (Rebel's Guard, Tetrakarn) |
| Tether, recovery, invincible movement | `STATE "IFrame"`, `STATE "SpeedMultiplier"`, `VELO` | Ren (Grappling Hook, Wings of Rebellion) |
| Install / form change | `AWAKENING` plus `AWK2` skills | all three |
| Gauge that fills on hits | `BRANCH` with `ULTGIB` | all three |
| Summon before the attack | `VISUAL` card, column, sphere and mesh | all three |

## Black Flash
No moveset here uses it. The random-critical branch and its `aoe_pulse` uses are gone, and
`tools/jjs.py` no longer lists the effect in `EFFECTS`, so a generator that adds it fails the
build instead of shipping it.

## Available bases (16)
Vessel, Ten Shadows, Honored One, Projection Sorcery, Blood Manipulator, Restless Gambler, Any, Heian Sukuna, Perfection, True Cannon, Switcher, Cursed Partners, Mahoraga, Head of the Hei, Defense Attorney, Choso.

## Not verified
- No code here or elsewhere was run in-game.
- A decode was not executed during research; the structure is from libjjs and community walkthroughs, which agree.
- The three source movesets are frame data and design notes, not JJS code: the mapping above is a design decision, not a translation.
- Credit and licensing of third-party codes is up to their authors, so none are copied into this repo.
