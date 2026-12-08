"""Yu Narukami, Persona 4 Arena Ultimax.

Move for move from the P4AU movelist (Dustloop): Zio, Swift Strike (the low slide with
Izanagi), Raging Lion (the diving overhead) and Heroic Bravery (the command grab), with
Lightning Flash as the super. Awakening adds Ziodyne and Myriad Truths from
Izanagi-no-Okami. Izanagi is drawn from Visual blocks (persona_figure). No Black Flash.
Analysis: docs/MOVESET-ANALYSIS.md.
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


def build():
    # M1: 5A-5AA-5AAA. Three cuts, then the jumping slash that launches.
    S = m1_chain([[13, 18], [13, 19], [13, 20], [13, 21]], STEEL, spark_color=LIGHTNING,
                 swing="slashes", hit="metal")
    S.append(dash("Quick Step", [13, 22], LIGHTNING, force=80, cooldown=2.2, accent=WHITE))

    # 1: Zio (236C). Izanagi (the figure) stands behind Yu, a bolt goes down the screen and the
    # impact shocks everything around it.
    B = {}
    line = [anim([1, 3]), *card_cut(IZANAGI), snd("lightning", 3, 0.8),
            *persona_figure(IZANAGI, time=0.5, pos=(0, 0, -3), lift=0.3),
            wait(0.15),
            *bolt("zio", LIGHTNING, "Beams", 8, B, cast=("lightning", 4), speed=105,
                  size=(3, 3, 12), time=0.55, stun=0.9, trail_color=IZANAGI),
            wait(0.4)]
    B["hit_zio"] += [visual("Weak Lightning", color=IZANAGI, amount=5, size=4, time=0.35,
                            projectile_tag="zio"),
                     spark(LIGHTNING, 5, 3, 0.3, (0, 0, 0), projectile_tag="zio"),
                     hitbox(projectile_tag="zio", size=(12, 10, 12), damage=3, stun=1.2,
                            stun_anim=True, attack_type="Explosion")]
    S.append(skill("Zio", line, key=1, cooldown=5, branches=B,
                   tip="Izanagi's bolt down the screen. The impact shocks everything near it."))

    # 2: Swift Strike (214C). The low slide: Yu and Izanagi go under pokes and projectiles.
    # The follow-up (the D version) travels further and ends in the lightning spear.
    B = {"follow": [snd("speed", 4, 0.7), *blade("metal", 2, 0.6),
                    velo(force=(0, 0, 60), time=0.2, track=True),
                    *trail(9, IZANAGI, size=4, alt=6, time=0.25, pos=(0, -2, 4),
                           rot=(0, 0, 90)),
                    *persona_strike(LIGHTNING, pos=(0, -1, 7), size=6, time=0.3),
                    hitbox(position=(0, -1, 5), size=(7, 5, 9), damage=4, stun=0.9,
                           stun_anim=True, branch_target="launch"),
                    wait(0.25)],
         "launch": launch_branch(up=16, fwd=26)}
    line = [anim([13, 1]), snd("unsheath", 0, 0.7),
            *persona_figure(IZANAGI, time=0.4, pos=(0, -1, -2), lift=0.0),
            state("SpeedMultiplier", value=1.4, time=0.5),
            velo(force=(0, 0, 100), time=0.4, track=True),
            *trail(0, STEEL, size=4, alt=6, time=0.4, pos=(0, -2, 4), rot=(0, 0, 90)),
            hitbox(position=(0, -2, 5), size=(7, 6, 12), damage=6, stun=1.2, stun_anim=True,
                   branch="follow"),
            wait(0.5)]
    S.append(skill("Swift Strike", line, key=2, cooldown=9, branches=B,
                   tip="Low slide with Izanagi: it goes under attacks. A hit leads into a "
                       "second pass."))

    # 3: Raging Lion (214A). Izanagi (the figure) dives with the katana, drawing a thin line of
    # light; the overhead lands and drives the target into the ground.
    B = {"hit": hit_branch("slashes", 6, 0.9, spark_color=LIGHTNING) + [shake("Light")],
         "slam": slam_branch(down=45, ragdoll=1.1)}
    line = [anim([13, 11]), *blade("swings_cloth", 6, 0.6), *card_cut(IZANAGI),
            *persona_figure(IZANAGI, time=0.6, pos=(0, 0, -2), lift=-1.0),
            velo(force=(0, 46, 34), time=0.35, track=True), wait(0.35),
            velo(force=(0, -80, 45), time=0.3, track=True),
            *trail(11, STEEL, size=4, alt=7, time=0.3, pos=(0, -1, 4), rot=(0, 90, 0)),
            *persona_strike(LIGHTNING, pos=(0, -1, 5), size=6, time=0.3),
            hitbox(position=(0, -2, 5), size=(8, 7, 9), damage=8, stun=1.3, stun_anim=True,
                   branch="hit", branch_target="slam"),
            wait(0.5)]
    S.append(skill("Raging Lion", line, key=3, cooldown=12, branches=B,
                   tip="Izanagi's diving overhead. Hits high and drives the target down."))

    # 4: Heroic Bravery (236B). The command grab: Yu closes the distance, Izanagi lifts the
    # target on the blade and throws it away. Unblockable.
    B = {"grab": [snd("strong_punches", 4, 0.9), snd("lightning", 8, 0.7),
                  *persona_strike(LIGHTNING, pos=(0, 2, 4), size=7, time=0.35),
                  hitbox(position=(0, 2, 4), size=(9, 10, 9), damage=9, stun=1.6,
                         stun_anim=True, branch_target="launch"),
                  add_awakening(3), wait(0.35)],
         "launch": launch_branch(up=26, fwd=8)}
    line = [anim([13, 16]), snd("quickdraw", 0, 0.7), state("IFrame", time=0.15),
            velo(force=(0, 0, 70), time=0.3, track=True),
            *persona_aura(IZANAGI, time=0.4, pos=(0, 0, -2), height=6),
            *trail(4, LIGHTNING, size=4, alt=7, time=0.3, rot=(0, 0, 90)),
            hitbox(position=(0, 1, 4), size=(8, 9, 8), damage=4, stun=0.4, stun_anim=True,
                   blockable=False, branch="grab"),
            wait(0.5)]
    S.append(skill("Heroic Bravery", line, key=4, cooldown=18, branches=B,
                   tip="Unblockable grab: Izanagi lifts the target on the blade and throws it."))

    # R: Lightning Flash (236236A/B). The super: a thrust that carries across the screen.
    line = [anim([13, 1]), state("IFrame", time=0.45), snd("lightning", 10, 0.9),
            snd("unsheath", 8, 0.8), screen(LIGHTNING, 0.3, 0.5),
            *persona_figure(IZANAGI, time=0.6, pos=(0, 0, -3), lift=1.0), wait(0.25),
            velo(force=(0, 0, 150), time=0.35, track=True),
            *trail(0, WHITE, size=6, alt=9, time=0.35, pos=(0, 0, 5)),
            *persona_strike(IZANAGI, pos=(0, 0, 7), size=9, time=0.4),
            hitbox(position=(0, 0, 6), size=(10, 8, 16), damage=14, stun=1.6, stun_anim=True,
                   branch_target="launch"),
            shake("Heavy", 0.3), wait(0.6)]
    S.append(skill("Lightning Flash", line, kind="SPECIAL", cooldown=22,
                   branches={"launch": launch_branch(up=22, fwd=26, ragdoll=1.2)},
                   tip="Super: a lightning thrust with long corner carry."))

    # Awakened 1: Ziodyne (236236C/D). Izanagi-no-Okami's sustained sweep: one long stream.
    line = [anim([1, 6]), snd("lightning", 5, 0.7), *card_cut(IZANAGI, accent=GOLD),
            *persona_figure(IZANAGI, time=0.9, pos=(0, 0, -3), lift=0.5, accent=GOLD),
            wait(0.35),
            *beam_line(LIGHTNING, 3, hits=10, step=0.09, reach=5, effect="Beams",
                       sound="lightning", size=(6, 6, 10), launch=True),
            screen(LIGHTNING, 0.3, 0.7), shake("Heavy", 0.4), wait(0.4)]
    S.append(skill("Ziodyne", line, key=1, cooldown=20, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=22, fwd=18)},
                   tip="Awakened only. Izanagi-no-Okami's lightning sweep across the arena."))

    # Awakened 4: Myriad Truths (222C+D). The instant kill: Yu drives the katana into the
    # floor, the ground lights up and Izanagi-no-Okami strikes with a column of light.
    line = [anim([1, 11]), state("IFrame", time=1.0), snd("unsheath", 12, 0.9),
            *card_cut(GOLD), screen(WHITE, 0.4, 1.0),
            *persona_figure(IZANAGI, time=1.0, pos=(0, 0, -3), lift=0.5, accent=GOLD),
            *telegraph(GOLD, pos=(0, 0, 10), size=16, time=0.8), wait(0.8),
            *persona_strike(WHITE, pos=(0, 0, 10), size=13, time=0.45),
            *aoe_pulse(GOLD, "Shine", 12, size=(28, 30, 28), pos=(0, 0, 10), stun=1.8,
                       branch_target="launch", sound=("shockwaves", 5)),
            visual("Mass Hit", color=GOLD, amount=8, size=5, time=0.5, position=(0, 0, 10)),
            shake("Heavy", 0.6), wait(0.6)]
    S.append(skill("Myriad Truths", line, key=4, cooldown=32, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=30, fwd=10, ragdoll=1.5)},
                   tip="Awakened only. Izanagi-no-Okami's column of light: the instant kill."))

    S.append(awakening("Izanagi-no-Okami", [1, 11], IZANAGI,
                       "Awaken into Izanagi-no-Okami: faster, higher jump; Ziodyne and "
                       "Myriad Truths unlocked.", speed=1.25, accent=GOLD,
                       sound=("lightning", 6), figure=True))
    return S
