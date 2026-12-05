"""Building blocks shared by the Persona movesets: visuals, sound (library.py) and branches."""
from jjs import *  # noqa: F401,F403
import library as lib

SLASH_ROT = [(0, 0, 35), (0, 0, -35), (0, 0, 90), (0, 0, 0)]


def snd(cat, i=0, vol=0.8, **kw):
    """Play a sound from the SFX library (deterministic pick)."""
    return sfx(lib.pick(cat, i), volume=vol, **kw)


def wmesh(i, color, size=3, alt_size=4.5, time=0.25, pos=(0, 0, 3), rot=(0, 0, 0)):
    """Wind-swing mesh that grows and fades: the slash trail."""
    return mesh(lib.mesh_id("wind_swings", i), color=color, size=size, alt_size=alt_size,
                time=time, position=pos, rotation=rot, opacity=0.2, alt_opacity=1)


def orb(color, size, alt_size, time=0.4, pos=(0, 0, 8), inside_out=False):
    """Expanding translucent sphere."""
    return mesh(lib.INSIDE_OUT_SPHERE if inside_out else lib.SPHERE, color=color, size=size,
                alt_size=alt_size, time=time, position=pos, opacity=0.35, alt_opacity=1)


def telegraph(color, pos=(0, 0, 10), size=8, time=0.5):
    """Ground warning ring so big moves are readable (and look good)."""
    return [visual("Ring", color=color, size=size, alt_size=size * 0.4, time=time, position=pos,
                   opacity=0.6, alt_opacity=0.1),
            visual("Circle Glow", color=color, size=size * 0.6, time=time, position=pos,
                   opacity=0.5, alt_opacity=0.2)]


def launch_branch(up=18, fwd=35, ragdoll=1.0):
    """Branch run on the *target*: knocks them away from the attacker."""
    return [velo(force=(0, up, fwd), time=0.3, fade=True, ragdoll=ragdoll,
                 relative_from_branch=True)]


def hit_branch(cat, i=0, awk=1.0):
    """Branch run by the *user* on a confirmed hit: impact sound + awakening gain."""
    return [snd(cat, i, 0.9), add_awakening(awk)]


def impact(tag, color, cat="blasts", i=0, fx="Sparks"):
    """Branch run by the user when projectile `tag` lands: effects at the projectile."""
    return [snd(cat, i, 0.9),
            visual(fx, color=color, amount=5, size=2, time=0.3, projectile_tag=tag),
            mesh(lib.SPHERE, color=color, size=1, alt_size=5, time=0.3, projectile_tag=tag,
                 opacity=0.3, alt_opacity=1)]


def m1_chain(anims, color, swing="slashes", hit="stabs", flash=None, dmg=(2, 2, 2.5, 4),
             windup=0.13, size=(6, 5, 6)):
    """Four MELEE entries: swing sound, trail mesh, hit sound, awakening gain.
    M1 4 launches and rolls a 25% Black Flash crit."""
    out = []
    for i, (a, d) in enumerate(zip(anims, dmg)):
        last = i == 3
        line = [
            anim(a), snd(swing, i * 3, 0.7),
            velo(force=(0, 0, 20), time=0.12, track=True),
            wait(windup),
            wmesh(i * 4, color, size=2.5, alt_size=3.5, time=0.2, rot=SLASH_ROT[i]),
            visual("Slash", color=color, size=3, time=0.2, position=(0, 0, 3),
                   rotation=SLASH_ROT[i], opacity=0.1, alt_opacity=1),
            hitbox(position=(0, 0, 4), size=size, damage=d, stun=0.6 if last else 0.4,
                   stun_anim=True, branch="hit", branch_target="launch" if last else "nil"),
        ]
        branches = {"hit": hit_branch(hit, i, 0.8 if last else 0.5)}
        if last:
            line.append(node("BRANCH", random="crit,plain,plain,plain", last_hit=0.3))
            branches["launch"] = launch_branch()
            branches["crit"] = [snd("shockwaves", 2, 1.0),
                                visual("Black Flash", color=flash or color, size=4, time=0.4,
                                       position=(0, 0, 4)),
                                visual("Shake Medium", time=0.2),
                                hitbox(position=(0, 0, 4), size=(7, 6, 7), damage=3, stun=0.8,
                                       stun_anim=True, hit_ragdoll=True),
                                add_awakening(3)]
            branches["plain"] = [wait(0.01)]
        line.append(wait(0.45 if last else 0.25))
        out.append(skill(f"M1 {i + 1}", line, kind="MELEE", branches=branches))
    return out


def dash(name, anim_ids, color, force=75, cooldown=2.5):
    line = [anim(anim_ids), snd("speed", 0, 0.7), snd("swings_cloth", 3, 0.6),
            state("IFrame", time=0.2),
            velo(force=(0, 0, force), time=0.2, track=True),
            visual("Afterimage2", color=color, time=0.4),
            visual("Wind Streak", color=color, size=2, time=0.3)]
    return skill(name, line, kind="CHASE", cooldown=cooldown, tip="Short invincible dash.")


def bolt(tag, color, effect, dmg, B, cast=("blasts", 0), speed=90, size=(3, 3, 5), time=1.2,
         stun=1.0, pos=(0, 0, 3), rot=(0, 0, 0), **kw):
    """Cast sound + projectile + glued visual. Registers its impact branch in dict B,
    which the caller passes to skill(branches=B)."""
    B[f"hit_{tag}"] = impact(tag, color)
    return [snd(*cast),
            projectile(projectile_tag=tag, position=pos, rotation=rot, size=size, speed=speed,
                       time=time, damage=dmg, stun=stun, stun_anim=True, attack_type="Bullet",
                       branch=f"hit_{tag}", **kw),
            visual(effect, color=color, projectile_tag=tag, time=time, size=2)]


def slash_hit(i, color, dmg, stun=0.4, snd_cat="slashes", size=(7, 6, 7), **hb):
    """One beat of a combo: swing sound, trail mesh, slash visual, hitbox."""
    return [snd(snd_cat, i * 2 + 1, 0.8),
            wmesh(i * 3 + 1, color, size=3, alt_size=4.5, time=0.2, rot=SLASH_ROT[i % 4]),
            visual("Slash", color=color, size=3.5, time=0.2, position=(0, 0, 3),
                   rotation=SLASH_ROT[i % 4], opacity=0.1, alt_opacity=1),
            hitbox(position=(0, 0, 4), size=size, damage=dmg, stun=stun, stun_anim=True, **hb)]


def aoe_pulse(color, effect, dmg, size=(22, 24, 22), pos=(0, 0, 8), stun=0.8,
              branch_target="nil", sound=("blasts", 0), fx_amount=6):
    """Sound + expanding sphere + burst + explosion hitbox at the same instant."""
    return [snd(*sound, 1.0),
            orb(color, 2, max(size) / 3, time=0.45, pos=pos),
            visual(effect, color=color, amount=fx_amount, size=4, time=0.4, position=pos),
            visual("Shake Light", time=0.2),
            hitbox(position=pos, size=size, damage=dmg, stun=stun, stun_anim=True,
                   attack_type="Explosion", branch_target=branch_target)]


def awakening(name, anim_ids, color, tip, duration=40, speed=1.2, sound=("lightning", 6)):
    line = [anim(anim_ids), snd(*sound, 1.0), snd("bass", 0, 1.0), state("IFrame", time=1.2),
            visual("Circle Glow", color=color, size=10, alt_size=14, time=1.2,
                   opacity=0.2, alt_opacity=1),
            orb(color, 2, 18, time=1.2, pos=(0, 0, 0), inside_out=True),
            visual("Screen Color", color=color, opacity=0.6, alt_opacity=1, time=1.0),
            visual("Shake Heavy", time=0.8), wait(1.2),
            state("SpeedMultiplier", value=speed, time=duration),
            state("JumpMultiplier", value=1.15, time=duration)]
    return skill(name, line, kind="AWAKENING", duration=duration, tip=tip)


BASE = HIDE_IN_AWAKENING     # shown only before awakening
EMPOWERED = AWAKENED_ONLY    # shown only while awakened
