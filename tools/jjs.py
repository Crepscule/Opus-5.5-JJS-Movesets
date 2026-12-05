"""Minimal Jujutsu Shenanigans (JJS) moveset builder + code codec.

Code format (see docs/JJS-CODE-FORMAT.md):  JSON array of skills -> zstd -> base64.
Node/field names follow the community library libjjs (MIT, FormunaGit/libjjs).
"""
import base64
import copy
import json

import zstandard

# --------------------------------------------------------------------------- codec


def encode(skills: list) -> str:
    raw = json.dumps(skills, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(zstandard.ZstdCompressor(level=3).compress(raw)).decode()


def decode(code: str) -> list:
    code = "".join(code.split())
    code += "=" * (-len(code) % 4)  # in-game exports sometimes drop padding
    raw = zstandard.ZstdDecompressor().decompressobj().decompress(base64.b64decode(code))
    return json.loads(raw.decode("utf-8"))


def expand(skills: list) -> list:
    """Readable form: the DATA string of every skill is parsed into an object."""
    return [{**s, "DATA": json.loads(s["DATA"])} for s in skills]


# --------------------------------------------------------------------------- nodes

_V = "0, 0, 0"
DEFAULTS = {
    "WAIT": {"TIME": 1},
    "SFX": {"ID": 12222253, "START": 0, "END": 500, "SPEED": 1, "VOLUME": 1, "FADE IN": 0,
            "FADE OUT": 0, "GLOBAL": False, "PROJECTILE TAG": "nil", "CANCEL": False},
    "ANIM": {"ANIM_USE": [1, 1], "PREVIEW": [0, 10], "SPEED": 1, "FADE IN": 0.1,
             "FADE OUT": 0, "LAST HIT": -1, "LOOPED": False},
    "VELO": {"FORCE": _V, "TIME": 0, "FADE": False, "TRACK": False, "LAST HIT": -1,
             "RAGDOLL": 0, "TRUE RAGDOLL": False, "RELATIVE FROM BRANCH": False},
    "HITBOX": {"POSITION": "0, 0, 4", "ROTATION": _V, "SIZE": "6, 6, 6", "STUN": 1,
               "STUN ANIM": False, "DAMAGE": 1, "DEBREE": 0, "ATTACK TYPE": "Melee",
               "BLOCKABLE": True, "360 BLOCK": False, "CANCEL ENEMY": True,
               "CLEAR KNOCKBACK": False, "CAN KILL": True, "HIT RAGDOLL": False,
               "HIT USER": False, "SINGLE TARGET": True, "BRANCH": "nil",
               "BRANCH TARGET": "nil", "BRANCH FINISHER": "nil",
               "PROJECTILE TAG": "nil", "IGNORE WAKEUP": False},
    "BRANCH": {"BRANCH": "nil", "RANDOM": "", "LAST HIT": -1},
    "VISUAL": {"EFFECT": "Slash", "TIME": 1, "POSITION": _V, "ROTATION": _V, "SIZE": 1,
               "COLOR": "255, 255, 255", "OPACITY": 0, "ALT POSITION": _V,
               "ALT ROTATION": _V, "ALT SIZE": 1, "ALT COLOR": "255, 255, 255",
               "ALT OPACITY": 0, "TEXTURE": 0, "BODY PART": "HumanoidRootPart",
               "EASING STYLE": "Linear", "EASING DIRECTION": "In",
               "PROJECTILE TAG": "nil", "VISUAL TAG": "nil", "AMOUNT": 1,
               "RUN ON SERVER": False, "RELATIVE FROM BRANCH": False,
               "CANCEL ON INTERRUPT": False, "CAN COLLIDE": False, "LAST HIT": -1},
    "PROJECTILE": {"DAMAGE": 1, "STUN": 1, "SPEED": 1, "SIZE": "6, 6, 6", "POSITION": _V,
                   "ROTATION": _V, "ATTACK TYPE": "Melee", "PROJECTILE TAG": "nil",
                   "REFLECT COUNT": 0, "FILTER INTERVAL": 1, "BRANCH": "nil",
                   "BRANCH TARGET": "nil", "BRANCH COLLIDED": "nil", "CONTINUE": False,
                   "HIT RAGDOLL": False, "STUN ANIM": False, "HIT USER": False,
                   "BLOCKABLE": True, "360 BLOCK": False, "CAN KILL": True,
                   "AIM LAST HIT": -1, "TIME": 1, "IGNORE WAKEUP": True, "DEBREE": 0,
                   "CANCEL ENEMY": True, "CACHE": True, "CLEAR KNOCKBACK": False},
    "COUNTER": {"TIME": 1, "STUN": 1, "ATTACK TYPE2": "Melee", "BRANCH": "nil",
                "BRANCH TARGET": "nil", "CANCEL ENEMY": True, "REMOVE ON HIT": True},
    "STATE": {"STATE": "Stun", "VALUE": 1, "TIME": 1, "DISABLE BURST": False,
              "CANCEL ON END": False, "LAST HIT": -1, "BRANCH": "nil", "CHECK": False},
    "TELEPORT": {"POSITION": _V, "ROTATION": _V, "PROJECTILE TAG": "nil", "LAST HIT": -1,
                 "RELATIVE FROM BRANCH": False},
    "ULTGIB": {"AMOUNT": 5},
    "HPGIB": {"AMOUNT": 5},
    "SETCD": {"KEY": -1, "COOLDOWN": -1},
}
_VECTOR_KEYS = {"POSITION", "ROTATION", "SIZE", "ALT POSITION", "ALT ROTATION", "FORCE",
                "COLOR", "ALT COLOR"}
_ALIASES = {"anim": "ANIM_USE", "attack_type2": "ATTACK TYPE2", "block360": "360 BLOCK"}
_ALT = {"COLOR": "ALT COLOR", "SIZE": "ALT SIZE", "OPACITY": "ALT OPACITY",
        "POSITION": "ALT POSITION", "ROTATION": "ALT ROTATION"}

# "Black Flash" is deliberately absent: this repo's movesets do not use it (see docs/RESEARCH.md),
# and leaving it out makes skill() reject it if a generator ever tries.
EFFECTS = set("""Cancel|Overlay|Shake Light|Clash|Melee Trail|Beams|Wind Streak|Star|Mesh|Light|
Billboard|Wind Expand|360 Wind|Whirl Slash|Camera|Beam|Circle Glow|Flames|Distortion|Star Outline|
Afterimage2|Field of View|Cleave|Cylinder|Energy Sparks|Blood|Cursed Energy|Block|Ring|
Sparks|Mass Hit|Burst|Wedge|Shake Heavy|Slash|Dismantle|Afterimage|Rough Energy|Screen Color|Sphere|
Weak Lightning|Wind Ring|Shine|Shake Medium|Visibility|Glow""".replace("\n", "").split("|"))


def node(kind: str, **kw) -> dict:
    """Build a node with every field present. kwargs are JSON keys, lower_snake_case."""
    n = {"K_NAME": kind, **copy.deepcopy(DEFAULTS[kind])}
    for k, val in kw.items():
        key = _ALIASES.get(k, k.rstrip("_").upper().replace("_", " "))
        if key not in n:
            raise KeyError(f"{kind} has no field {key!r}")
        if key in _VECTOR_KEYS and isinstance(val, (list, tuple)):
            val = ", ".join(str(x) for x in val)
        n[key] = val
    if kind == "VISUAL":  # alt values follow the main value unless given (static effect)
        for main, alt in _ALT.items():
            if alt not in {_ALIASES.get(k, k.rstrip("_").upper().replace("_", " ")) for k in kw}:
                n[alt] = n[main]
    return n


def wait(t): return node("WAIT", time=t)
def sfx(id, **kw): return node("SFX", id=id, **kw)
def mesh(mesh_id, **kw): return visual("Mesh", amount=mesh_id, **kw)  # mesh ID lives in AMOUNT
def anim(ids, **kw): return node("ANIM", anim=list(ids), **kw)
def velo(**kw): return node("VELO", **kw)
def hitbox(**kw): return node("HITBOX", **kw)
def visual(effect, **kw): return node("VISUAL", effect=effect, **kw)
def projectile(**kw): return node("PROJECTILE", **kw)
def counter(**kw): return node("COUNTER", **kw)
def state(name, **kw): return node("STATE", state=name, **kw)
def teleport(**kw): return node("TELEPORT", **kw)
def add_awakening(amount): return node("ULTGIB", amount=amount)
def add_health(amount): return node("HPGIB", amount=amount)


# --------------------------------------------------------------------------- skills

HIDE_IN_AWAKENING = {"AWK": True}   # base-only move
AWAKENED_ONLY = {"AWK2": True}      # hidden until awakened


def is_awakened(s: dict) -> bool:
    """True for a skill that only shows while awakened (built with AWAKENED_ONLY)."""
    return '"AWK2":true' in s["DATA"]


def is_base_only(s: dict) -> bool:
    """True for a skill hidden while awakened (built with HIDE_IN_AWAKENING)."""
    return '"AWK":true' in s["DATA"]

_BRANCH_FIELDS = ("BRANCH", "BRANCH TARGET", "BRANCH FINISHER", "BRANCH COLLIDED")


def skill(name, line, kind="SKILL", key=None, cooldown=0, tip="", prop=None, req=None,
          branches=None, duration=None, delay=None) -> dict:
    """kind: SKILL | SPECIAL | MELEE | CHASE | AWAKENING.  branches: {name: [nodes]}"""
    branches = branches or {}
    for n in line + [x for b in branches.values() for x in b]:
        if n["K_NAME"] == "VISUAL" and n["EFFECT"] not in EFFECTS:
            raise ValueError(f"{name}: unknown VISUAL effect {n['EFFECT']!r}")
        for f in _BRANCH_FIELDS:
            ref = n.get(f)
            if ref not in (None, "nil") and ref not in branches:
                raise ValueError(f"{name}: {f} -> missing branch {ref!r}")
        for ref in filter(None, (n.get("RANDOM") or "").replace(" ", "").split(",")):
            if ref not in branches:
                raise ValueError(f"{name}: RANDOM -> missing branch {ref!r}")
    data = {"Line": line, "Prop": prop or {}, "Req": req or []}
    if branches:
        data["Branch"] = {k: {"Line": v, "Req": []} for k, v in branches.items()}
    s = {"NAME": name, "DATA": json.dumps(data, separators=(",", ":")), "K_NAME": kind,
         "TOOL TIP": tip}
    if kind == "SKILL":
        s.update(COOLDOWN=cooldown, KEY=key)
    elif kind in ("SPECIAL", "CHASE"):
        s["COOLDOWN"] = cooldown
    elif kind == "AWAKENING":
        s["DURATION"] = duration
        if delay is not None:
            s["DELAY"] = delay
    return s
