# Opus 5.5 JJS Movesets

Custom movesets for **Jujutsu Shenanigans** (Roblox), written by Opus 5.5 and stored as importable codes.

## Browse

| Folder | What is in it |
|---|---|
| [`Games/`](Games/) | Movesets for characters from video games, one subfolder per game |
| [`Anime/`](Anime/) | The same characters as they appear in anime adaptations, one subfolder per anime |
| [`docs/`](docs/) | Research notes, code format spec, import guide, [asset library](docs/ASSET-LIBRARY.md), [moveset analysis](docs/MOVESET-ANALYSIS.md) |
| [`references/`](references/) | Other builders' packs, to decode and read (never copied into a moveset) |
| [`tools/`](tools/) | Python generators that build the codes, plus a decoder |

Each moveset folder holds `README.md` (move list and the code), `code.txt` (the code alone, for copy and paste) and `moveset.json` (readable decode).

## Movesets

| Character | Game | Anime | Concept |
|---|---|---|---|
| Yu Narukami | [Persona 4](Games/Persona-4/Yu-Narukami) | [Persona 4 The Animation](Anime/Persona-4-The-Animation) | Katana and Izanagi, from the P4AU kit: Zio, Swift Strike (low slide), Raging Lion (overhead), Heroic Bravery (grab), Lightning Flash; Izanagi is built from Visual blocks; awakens into Izanagi-no-Okami with Ziodyne and Myriad Truths |
| Makoto Yuki | [Persona 3](Games/Persona-3/Makoto-Yuki) | [Persona 3 The Movie](Anime/Persona-3-The-Movie) | Evoker summons with Orpheus and Thanatos: Agi, Mamudo, Shift and Cadenza; Thanatos on R; awakens into Messiah with Armageddon |
| Ren Amamiya | [Persona 5](Games/Persona-5/Ren-Amamiya) | [Persona 5 The Animation](Anime/Persona-5-The-Animation) | Joker's Smash kit: knife, Gun, Eiha, Grappling Hook, Rebel's Guard, All-Out Attack; Arsene upgrades every special (Eigaon, Wings of Rebellion, Tetrakarn / Makarakarn) |

Move lists follow each character's real moveset (see [docs/RESEARCH.md](docs/RESEARCH.md)
for the sources and [docs/MOVESET-ANALYSIS.md](docs/MOVESET-ANALYSIS.md) for the move by
move comparison). No moveset uses the Black Flash effect.

Ryu Ishigori (Jujutsu Kaisen), a long-range zoning design written with the Skill Builder prompt, is in [`Games/Jujutsu-Shenanigans/Ryu-Ishigori/moveset.md`](Games/Jujutsu-Shenanigans/Ryu-Ishigori/moveset.md). It is a design document with no `code.txt` yet, since it has not been built or checked in-game.

## Honest status

The codes are generated from the JJS code format as documented by the community (see [docs/JJS-CODE-FORMAT.md](docs/JJS-CODE-FORMAT.md)). The move lists are built from three published movesets — Yu in Persona 4 Arena Ultimax, Joker in Super Smash Bros. Ultimate, Makoto in Persona 3 Reload — but the codes themselves have not been loaded in-game, and balance numbers are first guesses. If an import fails or a move feels off, tell me which slot and I will fix the generator.

## Rebuilding

`pip install -r tools/requirements.txt && python tools/build.py`. A GitHub Action does this on every push to `tools/` and commits the result.
