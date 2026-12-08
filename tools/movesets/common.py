"""Building blocks shared by the three Persona movesets.

Every kit here comes from a published moveset, broken down in docs/MOVESET-ANALYSIS.md and
sourced in docs/RESEARCH.md. Sound and mesh IDs come from library.py; none of this was
verified in-game.
"""
from jjs import *  # noqa: F401,F403
import library as lib

SLASH_ROT = [(0, 0, 35), (0, 0, -35), (0, 0, 90), (0, 0, 0)]


# --------------------------------------------------------------------------- sound, light


GAIN = 0.4  # the library runs loud and moves stack several sounds: every SFX is scaled by this


def snd(cat, i=0, vol=0.8, **kw):
    """One sound from the SFX library (the pick is deterministic, so builds do not drift)."""
    return sfx(lib.pick(cat, i), volume=round(vol * GAIN, 3), **kw)


def blade(cat, i, vol=0.7, cloth=0.5):
    """A cut: the whoosh of the blade plus the cloth of the arm following it."""
    return [snd(cat, i, vol), snd("swings_cloth", i + 1, vol * cloth)]


def spark(color, amount=6, size=2, time=0.25, pos=(0, 0, 4), effect="Sparks", **kw):
    return visual(effect, color=color, amount=amount, size=size, time=time, position=pos, **kw)


def ring(color, size=3, alt=None, time=0.35, pos=(0, 0, 6), opacity=0.8, **kw):
    """Expanding ring: the readable edge of a hit."""
    return visual("Ring", color=color, size=size,
                  alt_size=size * 2.4 if alt is None else alt, time=time, position=pos,
                  opacity=opacity, alt_opacity=0.1, **kw)


def trail(i, color, size=2.5, alt=4.5, time=0.2, pos=(0, 0, 3), rot=(0, 0, 0), opacity=0.15,
          effect="Slash"):
    """The swing: a wind-swing mesh that grows and fades, with the slash plate inside it."""
    return [mesh(lib.mesh_id("wind_swings", i), color=color, size=size, alt_size=alt,
                 time=time, position=pos, rotation=rot, opacity=opacity, alt_opacity=1),
            visual(effect, color=color, size=size, time=time, position=pos, rotation=rot,
                   opacity=0.1, alt_opacity=1)]


def pillar(color, size=8, alt=12, time=0.4, pos=(0, 0, 6), opacity=0.15, **kw):
    """Column of light: a Persona's blow or a charged strike."""
    return visual("Cylinder", color=color, size=size, alt_size=alt, time=time, position=pos,
                  opacity=opacity, alt_opacity=1, **kw)


def orb(color, small=2, big=8, time=0.4, pos=(0, 0, 6), inside_out=False, opacity=0.35, **kw):
    """A sphere mesh that grows; inside_out opens as a shell around the user."""
    return mesh(lib.INSIDE_OUT_SPHERE if inside_out else lib.SPHERE, color=color, size=small,
                alt_size=big, time=time, position=pos, opacity=opacity, alt_opacity=1, **kw)


def screen(color, opacity=0.5, time=0.7):
    return visual("Screen Color", color=color, opacity=opacity, alt_opacity=1, time=time)


def shake(kind="Light", time=0.2):
    return visual(f"Shake {kind}", time=time)


def glow(color, size=2, alt=4, time=0.25, pos=(0, 0, 4), opacity=0.2, **kw):
    """The quick per-hit flare. Glow and Melee Trail are what community M1 codes put on
    every hit (references/SUMMARY.md: Glow x13, Melee Trail x12 in one M1 pack)."""
    return visual("Glow", color=color, size=size, alt_size=alt, time=time, position=pos,
                  opacity=opacity, alt_opacity=0.8, **kw)


def melee_trail(i, color, size=2.5, alt=4, time=0.2, rot=(0, 0, 0), pos=(0, 0, 3),
                opacity=0.15):
    """A cut: the wind-swing mesh with the Melee Trail plate over it."""
    return [mesh(lib.mesh_id("wind_swings", i), color=color, size=size, alt_size=alt, time=time,
                 position=pos, rotation=rot, opacity=opacity, alt_opacity=1),
            visual("Melee Trail", color=color, size=size, time=time, position=pos, rotation=rot,
                   opacity=0.25, alt_opacity=0.05)]


def clash(color, size=3, time=0.2, pos=(0, 0, 4), **kw):
    """Contact light: the most used hit effect in the reference packs (Clash x123 in the
    Meguna pack, x65 in Advanced Combat V1)."""
    return visual("Clash", color=color, size=size, alt_size=size * 1.6, time=time, position=pos,
                  opacity=0.9, alt_opacity=0.1, **kw)


def mass_hit(color, size=4, time=0.3, pos=(0, 0, 5), **kw):
    """Weight behind a hit: the heavier partner of Clash (Mass Hit x40 in one pack)."""
    return visual("Mass Hit", color=color, size=size, time=time, position=pos, opacity=0.8, **kw)


def beam_light(color, size=1.2, time=0.15, pos=(0, 2, 4), rot=(0, 0, 0), **kw):
    return visual("Light", color=color, size=size, time=time, position=pos, rotation=rot, **kw)


def wind_expand(color, size=2, alt=5, time=0.25, pos=(0, 0, 4), rot=(0, 0, 0), **kw):
    """The forward burst of air a swing leaves (Wind Expand x46 in the Meguna pack)."""
    return visual("Wind Expand", color=color, size=size, alt_size=alt, time=time, position=pos,
                  rotation=rot, opacity=0.5, alt_opacity=0.05, **kw)


def wind_ring(color, size=2, alt=5, time=0.3, pos=(0, 0, 3), **kw):
    """The ring a strong hit pushes out (Wind Ring x15 in a VFX pack)."""
    return visual("Wind Ring", color=color, size=size, alt_size=alt, time=time, position=pos,
                  opacity=0.6, alt_opacity=0.05, **kw)


def whirl(color, size=3, alt=5, time=0.25, pos=(0, 0, 4), **kw):
    """A spinning cut, for circular slashes."""
    return visual("Whirl Slash", color=color, size=size, alt_size=alt, time=time, position=pos,
                  opacity=0.5, alt_opacity=0.05, **kw)


def fov(size=1, time=0.35, amount=1):
    """Field of View: a camera pull. The reference packs use it on supers and big hits
    (x41 in Advanced Sword, x55 in one VFX pack) so the hit reads heavy."""
    return visual("Field of View", size=size, alt_size=size * 1.4, time=time, amount=amount,
                  opacity=1, alt_opacity=1)


def billboard(color, size=2, alt=4, time=0.4, pos=(0, 0, 4), opacity=0.6, texture=0, **kw):
    """A flat image plane. Community codes draw figures and symbols this way (Billboard
    x216 in one VFX pack, x39 in New VFX); the texture is left at the default."""
    return visual("Billboard", color=color, size=size, alt_size=alt, time=time, position=pos,
                  opacity=opacity, alt_opacity=1, texture=texture, **kw)


# --------------------------------------------------------------------------- personas


def card_cut(color, pos=(0, 4, 3), accent=None):
    """A Persona card cut in two: the P4/P5 summon, and the P3 awakening in the Movie."""
    return [snd("quickdraw", 0, 0.7), snd("debris", 1, 0.55),
            visual("Slash", color=accent or (255, 255, 255), size=3, time=0.18, position=pos,
                   rotation=(0, 0, 90), opacity=0.1, alt_opacity=1),
            visual("Star Outline", color=color, size=2, alt_size=6, time=0.32, position=pos,
                   opacity=0.1, alt_opacity=1),
            spark(color, 10, 2, 0.32, pos)]


def evoker(color, accent=None):
    """The Evoker to the temple: report, flash, and the Persona tearing out of the shot."""
    return [snd("gunshot_punch", 0, 0.9), snd("bass", 1, 0.75),
            spark((255, 255, 255), 8, 2, 0.2, (0, 4, 2)),
            visual("Star", color=accent or color, size=2, alt_size=7, time=0.35,
                   position=(0, 4, 2), opacity=0.2, alt_opacity=1),
            screen(color, 0.3, 0.5)]


def persona_aura(color, trail=None, time=0.7, pos=(0, 0, -3), height=10):
    """The Persona standing behind the user: ground glow, column, turning silhouette."""
    return [visual("Circle Glow", color=color, size=5, alt_size=9, time=time, position=pos,
                   opacity=0.15, alt_opacity=0.9),
            pillar(trail or color, height, height * 1.3, time, (pos[0], 4, pos[2]), 0.12),
            mesh(lib.mesh_id("spinning", 0), color=trail or color, size=height * 0.4,
                 alt_size=height * 0.85, time=time, position=(pos[0], 3, pos[2]),
                 opacity=0.1, alt_opacity=0.8),
            visual("Energy Sparks", color=color, amount=8, size=2, time=time,
                   position=(pos[0], 3, pos[2]))]


def persona_figure(color, time=0.8, pos=(0, 0, -3), lift=0.8, accent=None):
    """A Persona built from Visual blocks: a robed body with a head, a halo, two arms and a
    blade of light. Each part sits at a fixed offset from `pos` and rises by `lift` over `time`
    (ALT POSITION). Sizes and offsets are estimates and were not checked in-game."""
    x, y, z = pos

    def at(dx, dy, dz=0):
        return (x + dx, y + dy, z + dz)

    def part(effect, off, size, alt, rot=(0, 0, 0), opacity=0.5, c=None, **kw):
        p = at(*off)
        return visual(effect, color=c or color, size=size, alt_size=alt, time=time, position=p,
                      rotation=rot, opacity=opacity, alt_opacity=min(1, opacity + 0.4),
                      alt_position=(p[0], p[1] + lift, p[2]), **kw)

    head = at(0, 4.6, 0)
    return [
        visual("Circle Glow", color=color, size=5, alt_size=8, time=time, position=at(0, 0.2, 0),
               opacity=0.15, alt_opacity=0.8, alt_position=(x, y + lift, z)),
        part("Cylinder", (0, 2.4, 0), 2.6, 3.0, opacity=0.3),                       # robe
        part("Cylinder", (0, 2.6, 0), 1.2, 1.4, c=(255, 255, 255), opacity=0.25),   # chest light
        mesh(lib.SPHERE, color=color, size=1.1, alt_size=1.3, time=time, position=head,
             alt_position=(head[0], head[1] + lift, head[2]), opacity=0.5, alt_opacity=0.9),
        part("Ring", (0, 5.9, 0), 2.4, 2.8, opacity=0.8),                            # halo
        part("Cylinder", (-1.5, 2.9, 0), 0.9, 1.0, rot=(0, 0, 12), opacity=0.4),    # left arm
        part("Cylinder", (1.5, 2.9, 0), 0.9, 1.0, rot=(0, 0, -12), opacity=0.4),    # right arm
        part("Beam", (2.6, 1.6, -0.5), 3.5, 4.5, rot=(0, 0, -35), c=accent or (255, 255, 255),
             opacity=0.6),                                                          # blade
        visual("Energy Sparks", color=color, amount=8, size=2, time=time, position=head,
               alt_position=(head[0], head[1] + lift, head[2])),
    ]


def persona_strike(color, pos=(0, 0, 6), size=7, time=0.35, accent=None):
    """The Persona's blow landing: column, ring, shards and a shake."""
    return [pillar(color, size * 0.8, size * 0.3, time, pos, 0.1),
            ring(color, size * 0.5, size * 1.7, time, pos),
            spark(accent or color, 8, 3, time, pos),
            mesh(lib.mesh_id("impact", 0), color=color, size=size * 0.6, alt_size=size,
                 time=time, position=pos, opacity=0.2, alt_opacity=1),
            shake("Medium", 0.2)]


def telegraph(color, pos=(0, 0, 10), size=8, time=0.5):
    """Ground warning ring, so a big move can be read and dodged."""
    return [visual("Ring", color=color, size=size, alt_size=size * 0.4, time=time, position=pos,
                   opacity=0.6, alt_opacity=0.1),
            visual("Circle Glow", color=color, size=size * 0.6, time=time, position=pos,
                   opacity=0.5, alt_opacity=0.2)]


# --------------------------------------------------------------------------- branches


def launch_branch(up=18, fwd=35, ragdoll=1.0):
    """Run on the target: knocks them away from the attacker."""
    return [velo(force=(0, up, fwd), time=0.3, fade=True, ragdoll=ragdoll,
                 relative_from_branch=True)]


def slam_branch(down=45, ragdoll=1.2):
    """Run on the target: drives them into the ground."""
    return [velo(force=(0, -down, 0), time=0.25, ragdoll=ragdoll, relative_from_branch=True)]


def pull_branch(up=14, fwd=-26, ragdoll=0.6):
    """Run on the target: drags them back towards the attacker (a hook or a grab)."""
    return [velo(force=(0, up, fwd), time=0.3, ragdoll=ragdoll, relative_from_branch=True)]


def hit_branch(cat, i=0, awk=1.0, spark_color=None, pitch=0):
    """Run by the user on a confirmed hit: impact sound, sparks and awakening gauge."""
    out = [snd(cat, i + pitch, 0.9)]
    if spark_color:
        out.append(visual("Sparks", color=spark_color, amount=4, size=2, time=0.25,
                          position=(0, 0, 4)))
    return out + [add_awakening(awk)]


def impact(tag, color, cat="blasts", i=0, fx="Sparks", size=2, pos=(0, 0, 0)):
    """Run by the user when projectile `tag` lands. Clash, Mass Hit, sparks and a ring sit
    at the projectile, which is where a community code puts them."""
    return [snd(cat, i, 0.6), snd("debris", i + 1, 0.3),
            visual(fx, color=color, amount=5, size=size, time=0.25, position=pos,
                   projectile_tag=tag),
            clash(color, size + 1, 0.2, pos, projectile_tag=tag),
            mass_hit(color, size, 0.25, pos, projectile_tag=tag),
            ring(color, size, size * 2.4, 0.3, pos, projectile_tag=tag),
            mesh(lib.mesh_id("impact", i), color=color, size=size, alt_size=size * 2.6, time=0.3,
                 position=pos, projectile_tag=tag, opacity=0.2, alt_opacity=1)]


# --------------------------------------------------------------------------- melee


def m1_chain(anims, color, spark_color=None, swing="slashes", hit="stabs",
             dmg=(2, 2, 3, 4.5), windup=0.12, size=(6, 5, 6), finisher=True):
    """The M1 string, built like a community M1 code: a swing, a Melee Trail and a Glow on
    every hit, a Clash and a Wind Ring on the last, and a confirmed hit in the branch."""
    out = []
    for i, a in enumerate(anims):
        last = finisher and i == len(anims) - 1
        line = [anim(a), *blade(swing, i * 3 + 1, 0.6),
                velo(force=(0, 0, 18 + i * 2), time=0.12, track=True),
                wait(windup),
                *melee_trail(i * 4, color, size=2.5, alt=4, rot=SLASH_ROT[i % 4]),
                glow(spark_color or color, 1.4, 2.6, 0.2, (0, 0, 4)),
                hitbox(position=(0, 0, 4), size=size, damage=dmg[i % len(dmg)],
                       stun=0.7 if last else 0.4, stun_anim=True, branch="hit",
                       branch_target="launch" if last else "nil")]
        if last:
            line += [clash(spark_color or color, 4, 0.25, (0, 0, 5)),
                     wind_ring(spark_color or color, 1.5, 4, 0.3, (0, 0, 5))]
        branches = {"hit": hit_branch(hit, i, 0.9 if last else 0.5, spark_color)}
        if last:
            branches["hit"] += [glow(spark_color or color, 2, 4, 0.2, (0, 0, 3)),
                                mass_hit(color, 3, 0.2)]
            branches["launch"] = launch_branch()
        line.append(wait(0.5 if last else 0.22))
        out.append(skill(f"M1 {i + 1}", line, kind="MELEE", branches=branches))
    return out


def slash_hit(i, color, dmg, stun=0.4, snd_cat="slashes", size=(7, 6, 7), **hb):
    """One beat of a combo: swing, trail, cut and a hitbox."""
    return [snd(snd_cat, i * 2 + 1, 0.8),
            *trail(i * 3 + 1, color, size=3, alt=4.5, time=0.2, rot=SLASH_ROT[i % 4]),
            hitbox(position=(0, 0, 4), size=size, damage=dmg, stun=stun, stun_anim=True, **hb)]


def dash(name, anim_ids, color, force=75, cooldown=2.5, accent=None,
         tip="Short invincible dash."):
    line = [anim(anim_ids), snd("speed", 0, 0.7), snd("swings_cloth", 3, 0.55),
            state("IFrame", time=0.2),
            velo(force=(0, 0, force), time=0.2, track=True),
            visual("Afterimage2", color=accent or color, time=0.4),
            visual("Wind Streak", color=color, size=2, time=0.3)]
    return skill(name, line, kind="CHASE", cooldown=cooldown, tip=tip)


# --------------------------------------------------------------------------- ranged


def bolt(tag, color, effect, dmg, B, cast=("blasts", 0), speed=90, size=(3, 3, 5), time=1.2,
         stun=1.0, pos=(0, 0, 3), rot=(0, 0, 0), trail_color=None, **kw):
    """Cast sound, travelling projectile and its glued visual. The impact branch lands in B,
    which the caller passes to skill(branches=B)."""
    B[f"hit_{tag}"] = impact(tag, trail_color or color)
    return [snd(*cast),
            projectile(projectile_tag=tag, position=pos, rotation=rot, size=size, speed=speed,
                       time=time, damage=dmg, stun=stun, stun_anim=True, attack_type="Bullet",
                       branch=f"hit_{tag}", **kw),
            visual(effect, color=color, projectile_tag=tag, time=time, size=2),
            spark(trail_color or color, 4, 2, 0.2, pos)]


def muzzle(color, i=0, cat="gunshot_punch"):
    """Gunshot: report, muzzle flash and a short flash ring."""
    return [snd(cat, i, 0.9),
            spark(color, 4, 2, 0.15, (0, 2, 3)),
            visual("Star", color=color, size=1.5, time=0.12, position=(0, 2, 3))]


def beam_line(color, dmg, hits=8, step=0.1, reach=4.5, effect="Weak Lightning",
              sound="lightning", size=(6, 6, 10), launch=False):
    """A sustained multi-hit beam: each tick draws the beam further out and hits."""
    out = []
    for i in range(hits):
        last = i == hits - 1
        out += [snd(sound, i * 3, 0.55),
                visual(effect, color=color, amount=3, size=3, time=0.25,
                       position=(0, 2, 4 + reach * i)),
                hitbox(position=(0, 0, 6 + reach * i * 0.6), size=size, damage=dmg,
                       stun=0.9 if last else 0.25, stun_anim=True, single_target=False,
                       attack_type="Explosion",
                       branch_target="launch" if launch and last else "nil"),
                wait(step)]
    return out


def aoe_pulse(color, effect, dmg, size=(22, 24, 22), pos=(0, 0, 8), stun=0.8,
              branch_target="nil", sound=("blasts", 0), fx_amount=6):
    """Sound, spheres, Clash and Mass Hit, shake and the impact box at the same instant."""
    return [snd(*sound, 0.8),
            orb(color, 2, max(size) / 3, time=0.45, pos=pos),
            visual(effect, color=color, amount=fx_amount, size=4, time=0.4, position=pos),
            mesh(lib.mesh_id("explosions", 0), color=color, size=4, alt_size=8, time=0.35,
                 position=pos, opacity=0.2, alt_opacity=1),
            clash(color, max(size) / 4, 0.3, pos),
            mass_hit(color, max(size) / 5, 0.35, pos),
            shake("Light", 0.2),
            hitbox(position=pos, size=size, damage=dmg, stun=stun, stun_anim=True,
                   attack_type="Explosion", branch_target=branch_target)]


# --------------------------------------------------------------------------- awakening


def awakening(name, anim_ids, color, tip, duration=40, speed=1.25, accent=None,
              sound=("lightning", 6), summon="card", figure=False, model=None):
    """The install: summon, the Persona behind the user, a screen wash, lasting speed and jump.
    `model` replaces the generic body with a character's own figure (a list of VISUAL nodes)."""
    call = evoker(color, accent) if summon == "evoker" else card_cut(color, accent=accent)
    if model:
        body = model
    elif figure:
        body = persona_figure(color, time=1.2, pos=(0, 0, -3), lift=1.0, accent=accent)
    else:
        body = persona_aura(color, trail=accent, time=1.2, pos=(0, 0, -3), height=14)
    line = [anim(anim_ids), snd(*sound, 0.9), snd("bass", 0, 0.9), state("IFrame", time=1.2),
            *call, snd("speed", 2, 0.5),
            fov(1.1, 0.5), *body,
            visual("Circle Glow", color=color, size=10, alt_size=16, time=1.2,
                   opacity=0.2, alt_opacity=1),
            orb(color, 2, 22, time=1.2, pos=(0, 0, 0), inside_out=True),
            screen(color, 0.5, 1.0), shake("Heavy", 0.6), wait(1.2),
            state("SpeedMultiplier", value=speed, time=duration),
            state("JumpMultiplier", value=1.15, time=duration)]
    return skill(name, line, kind="AWAKENING", duration=duration, tip=tip)


BASE = HIDE_IN_AWAKENING     # shown only before awakening
EMPOWERED = AWAKENED_ONLY    # shown only while awakened
