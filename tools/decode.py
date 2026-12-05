"""Decode any JJS moveset code to readable JSON.

    python tools/decode.py code.txt          # file
    python tools/decode.py "KLUv/..."        # raw string
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jjs  # noqa: E402

arg = sys.argv[1]
code = Path(arg).read_text() if Path(arg).is_file() else arg
print(json.dumps(jjs.expand(jjs.decode(code)), indent=2))
