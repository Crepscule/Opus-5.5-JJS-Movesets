# Opus 5.5 JJS Movesets

Custom movesets for **Jujutsu Shenanigans** (Roblox), written by Opus 5.5 and stored as importable codes.

## Browse

| Folder | What is in it |
|---|---|
| [`Games/`](Games/) | Movesets for characters from video games, one subfolder per game |
| [`Anime/`](Anime/) | The same characters as they appear in anime adaptations, one subfolder per anime |
| [`docs/`](docs/) | Research notes, code format spec, import guide, [asset library](docs/ASSET-LIBRARY.md) |
| [`tools/`](tools/) | Python generators that build the codes, plus a decoder |

Each moveset folder holds `README.md` (move list and the code), `code.txt` (the code alone, for copy and paste) and `moveset.json` (readable decode).

## Movesets

| Character | Game | Anime | Concept |
|---|---|---|---|
| Yu Narukami | [Persona 4](Games/Persona-4/Yu-Narukami) | [Persona 4 The Animation](Anime/Persona-4-The-Animation) | Katana and Zio, awakens into Magatsu-Izanagi |
| Makoto Yuki | [Persona 3](Games/Persona-3/Makoto-Yuki) | [Persona 3 The Movie](Anime/Persona-3-The-Movie) | Sword and Bufu ice, Orpheus counter, awakens into Thanatos |
| Ren Amamiya | [Persona 5](Games/Persona-5/Ren-Amamiya) | [Persona 5 The Animation](Anime/Persona-5-The-Animation) | Dagger, gun, grapple and stealth, awakens into Satanael |

## Honest status

The codes are generated from the JJS code format as documented by the community (see [docs/JJS-CODE-FORMAT.md](docs/JJS-CODE-FORMAT.md)). Nobody has loaded them in-game yet, and balance numbers are first guesses. If an import fails or a move feels off, tell me which slot and I will fix the generator.

## Rebuilding

`pip install -r tools/requirements.txt && python tools/build.py`. A GitHub Action does this on every push to `tools/` and commits the result.
