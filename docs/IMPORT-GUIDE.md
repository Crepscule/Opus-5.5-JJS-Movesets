# Importing a code in-game

1. You need the **Custom Character** gamepass.
2. Join a private server and enter Build Mode.
3. Place a **Character Block**.
4. Open **Configure**.
5. Tap the box with the downward arrow (bottom right).
6. Paste the **entire** code from `code.txt` and confirm.
7. Choose a base. Every moveset here lists a suggested base; "Any" means pick whatever you like, since these use base moves only through their own animation IDs.

Tips

- Reddit and chat apps mangle very long strings. Copy from `code.txt` on GitHub (the Copy button on the raw view) instead.
- If the import silently does nothing, the string was truncated. Codes should end without whitespace and begin with `KLUv/`.
- Paste into <https://shenanigeditor.com/> or <https://jjsskillbuilder.com/> to inspect or tweak a code, or run `python tools/decode.py code.txt` for a readable dump.
