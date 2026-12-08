"""Yu Narukami, Persona 4 Arena Ultimax.

Move for move from the P4AU movelist (Dustloop): Zio, Swift Strike (the low slide with
Izanagi), Raging Lion (the diving overhead) and Heroic Bravery (the command grab), with
Lightning Flash as the super. Awakening adds Ziodyne and Myriad Truths.

Izanagi is built out of Visual blocks (a coat, a masked head, shoulders, a spear and the
lightning around him). The effect and sound choices follow what the reference packs in
references/SUMMARY.md actually use: Glow and Melee Trail on every hit, Clash and Mass Hit on
contact, Wind Expand and Wind Ring on the heavy moves, Field of View and Screen Color only on
the supers. No Black Flash. Analysis: docs/MOVESET-ANALYSIS.md.
"""
from movesets.common import *

META = dict(
    slug="yu-narukami", character="Yu Narukami", series="Persona 4 Arena Ultimax",
    path="Games/Persona-4/Yu-Narukami", base="Any",
    blurb="The P4AU kit: Zio's bolt, Swift Strike's low slide, Raging Lion's overhead, "
          "Heroic Bravery's grab and the Lightning Flash super. Awakened: Izanagi-no-Okami "
          "with Ziodyne and Myriad Truths.",
)

IZANAGI = (120, 170, 255)
LIGHTNING = (255, 235, 90)
STEEL = (225, 235, 255)
GOLD = (255, 205, 80)
WHITE = (245, 250, 255)


def izanagi(color=IZANAGI, accent=STEEL, time=0.9, pos=(0, 0, -3), lift=0.8, scale=1.0,
            blade_color=LIGHTNING):
    """Izanagi out of Visual blocks: a long coat, the masked head, the shoulders, the spear
    and the lightning around him. Every part sits at a fixed offset from `pos` and rises by
    `lift` over `time` through ALT POSITION, so the figure fades in and lifts as it is
    summoned. The mask plate is a Billboard with its texture left at the default, and the
    sizes are estimates: nothing here was checked in-game."""
    x, y, z = pos

    def at(dx, dy, dz=0.0):
        return (x + dx * scale, y + dy * scale, z + dz * scale)

    def part(effect, dx, dy, size, alt, dz=0.0, rot=(0, 0, 0), opacity=0.35, c=None):
        p = at(dx, dy, dz)
        return visual(effect, color=c or color, size=size * scale, alt_size=alt * scale,
                      time=time, position=p, rotation=rot, opacity=opacity,
                      alt_opacity=min(1.0, opacity + 0.5),
                      alt_position=(p[0], p[1] + lift, p[2]))

    def piece(mesh_cat, i, dx, dy, size, alt, dz=0.0, rot=(0, 0, 0), opacity=0.4, c=None):
        p = at(dx, dy, dz)
        return mesh(lib.mesh_id(mesh_cat, i), color=c or color, size=size * scale,
                    alt_size=alt * scale, time=time, position=p, rotation=rot, opacity=opacity,
                    alt_opacity=min(1.0, opacity + 0.5),
                    alt_position=(p[0], p[1] + lift, p[2]))

    return [
        part("Circle Glow", 0, 0.1, 5, 8, opacity=0.12),                        # ground glow
        piece("spinning", 0, 0, 2.6, 2.2, 3.0, opacity=0.25),                   # long coat
        part("Cylinder", 0, 2.7, 1.9, 2.3, opacity=0.28),                       # coat body
        part("Cylinder", 0, 3.0, 1.1, 1.3, c=WHITE, opacity=0.2),               # coat lining
        part("Beam", -1.7, 3.2, 2.2, 2.6, rot=(0, 0, 18), opacity=0.3),         # left shoulder
        part("Beam", 1.7, 3.2, 2.2, 2.6, rot=(0, 0, -18), opacity=0.3),         # right shoulder
        piece("impact", 0, 0, 4.5, 1.2, 1.6, opacity=0.5, c=WHITE),             # masked head
        part("Billboard", 0, 4.3, 1.5, 2.0, opacity=0.3),                        # flat mask
        part("Glow", 0, 4.5, 1.4, 2.4, opacity=0.35),                            # mask light
        part("Ring", 0, 5.3, 1.8, 2.4, opacity=0.55),                            # crown
        part("Beam", 2.5, 3.0, 4.4, 4.8, rot=(0, 0, -62), c=accent, opacity=0.5),   # spear
        part("Whirl Slash", 3.0, 1.2, 1.6, 2.8, rot=(0, 0, -62), c=blade_color,
             opacity=0.6),                                                        # spear blade
        part("Weak Lightning", 0, 3.4, 2.2, 3.4, opacity=0.4),                    # arcs
        part("Wind Ring", 0, 1.4, 2.6, 4.4, opacity=0.35),                        # aura ring
        part("Energy Sparks", 0, 3.2, 2.0, 3.0, opacity=0.6),                      # sparks
    ]


def build():
    # M1: 5A-5AA-5AAA. Three cuts, then the jumping slash that launches. Every hit is a
    # Melee Trail plus a Glow, and the last one lands with a Clash and a Wind Ring.
    S = m1_chain([[13, 18], [13, 19], [13, 20], [13, 21]], STEEL, spark_color=LIGHTNING,
                 swing="slashes", hit="metal")
    S.append(dash("Quick Step", [13, 22], LIGHTNING, force=80, cooldown=2.2, accent=WHITE))

    # 1: Zio (236C). Yu cuts the card, Izanagi stands behind him with the spear charged and
    # a bolt runs down the screen; the impact shocks everything near it.
    B = {}
    line = [anim([1, 3]), *card_cut(IZANAGI), snd("lightning", 3, 0.5),
            *izanagi(IZANAGI, STEEL, time=0.55, lift=1.1, scale=0.9),
            glow(LIGHTNING, 2, 4, 0.3, (2, 3, 4)), wait(0.15),
            *bolt("zio", LIGHTNING, "Beams", 8, B, cast=("lightning", 4), speed=105,
                  size=(3, 3, 12), time=0.55, stun=0.9, trail_color=IZANAGI),
            wait(0.4)]
    B["hit_zio"] += [clash(LIGHTNING, 4, 0.25, (0, 0, 0), projectile_tag="zio"),
                     mass_hit(IZANAGI, 5, 0.3, (0, 0, 0), projectile_tag="zio"),
                     visual("Weak Lightning", color=IZANAGI, amount=4, size=4, time=0.3,
                            projectile_tag="zio"),
                     spark(LIGHTNING, 5, 3, 0.3, (0, 0, 0), projectile_tag="zio"),
                     hitbox(projectile_tag="zio", size=(12, 10, 12), damage=3, stun=1.2,
                            stun_anim=True, attack_type="Explosion")]
    S.append(skill("Zio", line, key=1, cooldown=5, branches=B,
                   tip="Izanagi's bolt down the screen. The impact shocks everything near it."))

    # 2: Swift Strike (214C). The low slide: Yu and Izanagi go under pokes and projectiles.
    # A hit leads into the second pass, which ends in the spear.
    B = {"follow": [snd("speed", 4, 0.5), *blade("metal", 2, 0.5),
                    velo(force=(0, 0, 60), time=0.2, track=True),
                    *melee_trail(9, IZANAGI, size=4, alt=6, time=0.25, pos=(0, -2, 4),
                                 rot=(0, 0, 90)),
                    clash(LIGHTNING, 4, 0.25, (0, -1, 4)),
                    wind_ring(IZANAGI, 1.6, 4, 0.3, (0, -2, 4)),
                    *persona_strike(LIGHTNING, pos=(0, -1, 7), size=6, time=0.3),
                    hitbox(position=(0, -1, 5), size=(7, 5, 9), damage=4, stun=0.9,
                           stun_anim=True, branch_target="launch"),
                    wait(0.25)],
         "launch": launch_branch(up=16, fwd=26)}
    line = [anim([13, 1]), snd("unsheath", 0, 0.5), *card_cut(IZANAGI),
            *izanagi(IZANAGI, STEEL, time=0.45, lift=0.1, scale=0.85, pos=(0, -1, -1)),
            state("SpeedMultiplier", value=1.4, time=0.5),
            velo(force=(0, 0, 100), time=0.4, track=True),
            *melee_trail(0, STEEL, size=4, alt=6, time=0.4, pos=(0, -2, 4), rot=(0, 0, 90)),
            wind_expand(IZANAGI, 2, 5, 0.3, (0, -2, 4), rot=(0, 0, 90)),
            hitbox(position=(0, -2, 5), size=(7, 6, 12), damage=6, stun=1.2, stun_anim=True,
                   branch="follow"),
            wait(0.5)]
    S.append(skill("Swift Strike", line, key=2, cooldown=9, branches=B,
                   tip="Low slide with Izanagi: it goes under attacks. A hit leads into a "
                       "second pass."))

    # 3: Raging Lion (214A). The diving overhead thrust; B is the feint. Yu leaps, the
    # camera pulls in, and the spear comes down.
    B = {"hit": hit_branch("slashes", 6, 0.9, spark_color=LIGHTNING),
         "slam": slam_branch(down=45, ragdoll=1.1)}
    line = [anim([13, 11]), *blade("swings_cloth", 6, 0.5),
            *izanagi(IZANAGI, STEEL, time=0.6, lift=0.6, scale=0.95, pos=(0, 0, -2)),
            fov(0.9, 0.35),
            velo(force=(0, 46, 34), time=0.35, track=True), wait(0.35),
            velo(force=(0, -80, 45), time=0.3, track=True),
            *melee_trail(11, STEEL, size=4, alt=7, time=0.3, pos=(0, -1, 4), rot=(0, 90, 0)),
            *persona_strike(LIGHTNING, pos=(0, -1, 5), size=6, time=0.3),
            wind_expand(LIGHTNING, 2, 6, 0.25, (0, -1, 5), rot=(0, 90, 0)),
            hitbox(position=(0, -2, 5), size=(8, 7, 9), damage=8, stun=1.3, stun_anim=True,
                   branch="hit", branch_target="slam"),
            wait(0.5)]
    S.append(skill("Raging Lion", line, key=3, cooldown=12, branches=B,
                   tip="Izanagi's diving overhead. Hits high and drives the target down."))

    # 4: Heroic Bravery (236B). The command grab: Yu closes the distance, Izanagi lifts the
    # target on the spear and throws it away. Unblockable.
    B = {"grab": [snd("strong_punches", 4, 0.6), snd("lightning", 8, 0.4),
                  *izanagi(IZANAGI, LIGHTNING, time=0.5, lift=1.4, scale=1.0, pos=(0, 1, 2)),
                  clash(LIGHTNING, 5, 0.25, (0, 2, 4)),
                  mass_hit(IZANAGI, 5, 0.3, (0, 2, 4)),
                  hitbox(position=(0, 2, 4), size=(9, 10, 9), damage=9, stun=1.6,
                         stun_anim=True, branch_target="launch"),
                  add_awakening(3), wait(0.35)],
         "launch": launch_branch(up=26, fwd=8)}
    line = [anim([13, 16]), snd("quickdraw", 0, 0.5), state("IFrame", time=0.15),
            velo(force=(0, 0, 70), time=0.3, track=True),
            *melee_trail(4, LIGHTNING, size=4, alt=7, time=0.3, rot=(0, 0, 90)),
            glow(LIGHTNING, 1.6, 3, 0.3, (0, 1, 4)),
            hitbox(position=(0, 1, 4), size=(8, 9, 8), damage=4, stun=0.4, stun_anim=True,
                   blockable=False, branch="grab"),
            wait(0.5)]
    S.append(skill("Heroic Bravery", line, key=4, cooldown=18, branches=B,
                   tip="Unblockable grab: Izanagi lifts the target on the spear and throws it."))

    # R: Lightning Flash (236236A/B). The super: a thrust that carries across the screen,
    # with the camera pull and the screen wash.
    line = [anim([13, 1]), state("IFrame", time=0.45), snd("lightning", 10, 0.4),
            snd("unsheath", 8, 0.4), snd("bass", 2, 0.3),
            screen(LIGHTNING, 0.3, 0.5), fov(1.0, 0.4),
            *izanagi(IZANAGI, GOLD, time=0.7, lift=1.0, scale=1.0), wait(0.25),
            velo(force=(0, 0, 150), time=0.35, track=True),
            *melee_trail(0, WHITE, size=6, alt=9, time=0.35, pos=(0, 0, 5)),
            glow(WHITE, 3, 6, 0.35, (0, 0, 5)),
            wind_expand(LIGHTNING, 3, 8, 0.3, (0, 0, 5)),
            *persona_strike(IZANAGI, pos=(0, 0, 7), size=9, time=0.4),
            hitbox(position=(0, 0, 6), size=(10, 8, 16), damage=14, stun=1.6, stun_anim=True,
                   branch_target="launch"),
            shake("Heavy", 0.3), wait(0.6)]
    S.append(skill("Lightning Flash", line, kind="SPECIAL", cooldown=22,
                   branches={"launch": launch_branch(up=22, fwd=26, ragdoll=1.2)},
                   tip="Super: a lightning thrust with long corner carry."))

    # Awakened 1: Ziodyne (236236C/D). Izanagi-no-Okami's sustained sweep: one long
    # stream of hits, each with a beam and the lightning plate.
    line = [anim([1, 6]), snd("lightning", 5, 0.4), *card_cut(IZANAGI, accent=GOLD),
            *izanagi(IZANAGI, GOLD, time=0.9, lift=1.2, scale=1.05), wait(0.35),
            *beam_line(LIGHTNING, 3, hits=10, step=0.09, reach=5, effect="Beams",
                       sound="lightning", size=(6, 6, 10), launch=True),
            screen(LIGHTNING, 0.3, 0.7), fov(1.1, 0.5), shake("Heavy", 0.4), wait(0.4)]
    S.append(skill("Ziodyne", line, key=1, cooldown=20, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=22, fwd=18)},
                   tip="Awakened only. Izanagi's lightning sweep across the arena."))

    # Awakened 4: Myriad Truths (222C+D). The instant kill: Yu drives the katana into the
    # floor, the ground lights up and Izanagi-no-Okami strikes with a column of light.
    line = [anim([1, 11]), state("IFrame", time=1.0), snd("unsheath", 12, 0.5),
            *card_cut(GOLD), screen(WHITE, 0.4, 1.0), fov(1.2, 0.6),
            *izanagi(IZANAGI, GOLD, time=1.1, lift=1.4, scale=1.2, blade_color=WHITE),
            *telegraph(GOLD, pos=(0, 0, 10), size=16, time=0.8), wait(0.8),
            *persona_strike(WHITE, pos=(0, 0, 10), size=13, time=0.45),
            clash(WHITE, 8, 0.3, (0, 0, 10)), mass_hit(GOLD, 7, 0.35, (0, 0, 10)),
            *aoe_pulse(GOLD, "Shine", 12, size=(28, 30, 28), pos=(0, 0, 10), stun=1.8,
                       branch_target="launch", sound=("shockwaves", 5)),
            visual("Star", color=WHITE, amount=6, size=6, time=0.5, position=(0, 0, 10)),
            shake("Heavy", 0.6), wait(0.6)]
    S.append(skill("Myriad Truths", line, key=4, cooldown=32, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=30, fwd=10, ragdoll=1.5)},
                   tip="Awakened only. Izanagi-no-Okami's column of light: the instant kill."))

    S.append(awakening("Izanagi-no-Okami", [1, 11], IZANAGI,
                       "Awaken into Izanagi-no-Okami: faster, higher jump; Ziodyne and "
                       "Myriad Truths unlocked.", speed=1.25, accent=GOLD,
                       sound=("lightning", 6),
                       model=izanagi(IZANAGI, GOLD, time=1.2, lift=1.2, scale=1.15,
                                     blade_color=WHITE)))
    return S
