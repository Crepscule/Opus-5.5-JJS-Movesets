"""Building blocks shared by the Persona movesets."""
from jjs import *  # noqa: F401,F403

SLASH_ROT = [(0, 0, 35), (0, 0, -35), (0, 0, 90), (0, 0, 0)]


def launch_branch(up=18, fwd=35, ragdoll=1.0):
    """Branch run on the *target*: knocks them away from the attacker."""
    return [velo(force=(0, up, fwd), time=0.3, fade=True, ragdoll=ragdoll,
                 relative_from_branch=True)]


def m1_chain(anims, color, dmg=(2, 2, 2.5, 4), windup=0.13, size=(6, 5, 6)):
    """Four MELEE entries. M1 4 launches the target."""
    out = []
    for i, (a, d) in enumerate(zip(anims, dmg)):
        last = i == 3
        line = [
            anim(a),
            velo(force=(0, 0, 20), time=0.12, track=True),
            wait(windup),
            visual("Slash", color=color, size=3, time=0.2, position=(0, 0, 3),
                   rotation=SLASH_ROT[i], opacity=0.1, alt_opacity=1),
            hitbox(position=(0, 0, 4), size=size, damage=d, stun=0.6 if last else 0.4,
                   stun_anim=True, branch_target="launch" if last else "nil"),
            wait(0.45 if last else 0.25),
        ]
        out.append(skill(f"M1 {i + 1}", line, kind="MELEE",
                         branches={"launch": launch_branch()} if last else None))
    return out


def dash(name, anim_ids, color, force=75, cooldown=2.5):
    line = [anim(anim_ids), state("IFrame", time=0.2),
            velo(force=(0, 0, force), time=0.2, track=True),
            visual("Afterimage2", color=color, time=0.4)]
    return skill(name, line, kind="CHASE", cooldown=cooldown, tip="Short invincible dash.")


def bolt(tag, color, effect, dmg, speed=90, size=(3, 3, 5), time=1.2, stun=1.0,
         pos=(0, 0, 3), rot=(0, 0, 0), **kw):
    """A projectile plus a visual glued to it."""
    return [projectile(projectile_tag=tag, position=pos, rotation=rot, size=size, speed=speed,
                       time=time, damage=dmg, stun=stun, stun_anim=True,
                       attack_type="Bullet", **kw),
            visual(effect, color=color, projectile_tag=tag, time=time, size=2)]


def aoe_pulse(color, effect, dmg, size=(22, 24, 22), pos=(0, 0, 8), stun=0.8, branch_target="nil",
              fx_amount=6):
    """Visual burst + explosion hitbox at the same instant."""
    return [visual(effect, color=color, amount=fx_amount, size=4, time=0.4, position=pos),
            visual("Shake Light", time=0.2),
            hitbox(position=pos, size=size, damage=dmg, stun=stun, stun_anim=True,
                   attack_type="Explosion", branch_target=branch_target)]


def awakening(name, anim_ids, color, tip, duration=35, speed=1.2):
    line = [anim(anim_ids), state("IFrame", time=1.2),
            visual("Circle Glow", color=color, size=10, alt_size=14, time=1.2,
                   opacity=0.2, alt_opacity=1),
            visual("Screen Color", color=color, opacity=0.6, alt_opacity=1, time=1.0),
            visual("Shake Heavy", time=0.8), wait(1.2),
            state("SpeedMultiplier", value=speed, time=duration),
            state("JumpMultiplier", value=1.15, time=duration)]
    return skill(name, line, kind="AWAKENING", duration=duration, tip=tip)
