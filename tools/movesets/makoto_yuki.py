"""Makoto Yuki, Persona 3 Reload.

The Evoker summons for every Persona action: Orpheus' flame (Agi), Thanatos' curse wave
(Mamudo), the Shift turn pass and Cadenza, the Orpheus + Apsaras fusion spell; Thanatos
takes the R slot. Awakening fuses Orpheus and Thanatos into Messiah and unlocks Armageddon
(Helel + Satan). No Black Flash. Analysis: docs/MOVESET-ANALYSIS.md.
"""
from movesets.common import *

META = dict(
    slug="makoto-yuki", character="Makoto Yuki", series="Persona 3 Reload",
    path="Games/Persona-3/Makoto-Yuki", base="Any",
    blurb="Evoker summons: Orpheus' flame (Agi), Thanatos' curse wave (Mamudo), Shift and "
          "Cadenza's heal; Thanatos on R. Awakened: Messiah, with Armageddon.",
)

PLATINUM = (235, 240, 255)
FLAME = (255, 140, 60)
ORPHEUS = (200, 185, 255)
DEATH = (95, 45, 150)
MOON = (225, 235, 255)
MESSIAH = (255, 248, 205)


def build():
    # M1: the one-handed sword. Three cuts, then the overhead cut that launches.
    S = m1_chain([[17, 13], [17, 14], [17, 15], [17, 16]], PLATINUM, spark_color=FLAME,
                 swing="swings_cloth", hit="metal")
    S.append(dash("Moonlit Step", [16, 6], MOON, force=78, cooldown=2.4, accent=PLATINUM))

    # 1: Agi (Orpheus). Evoker shot, Orpheus behind him, a flame thrown forward that keeps
    # burning where it lands.
    B = {}
    line = [anim([1, 3]), *evoker(ORPHEUS),
            *persona_aura(ORPHEUS, trail=FLAME, time=0.5, height=6), wait(0.2),
            *bolt("agi", FLAME, "Flames", 7, B, cast=("fire", 1), speed=85, size=(3, 4, 7),
                  time=0.8, stun=1.0, trail_color=FLAME), wait(0.4)]
    B["hit_agi"] += [visual("Flames", color=FLAME, amount=6, size=4, time=0.5,
                            projectile_tag="agi"),
                     orb(FLAME, 1, 6, 0.4, (0, 0, 0), projectile_tag="agi")]
    S.append(skill("Agi", line, key=1, cooldown=6, branches=B,
                   tip="Orpheus' flame: a fire bolt that keeps burning at the impact."))

    # 2: Mamudo (Thanatos). A curse wave along the ground: a long stun and no launch, so it
    # is a starter rather than a finisher.
    B = {}
    line = [anim([1, 2]), *evoker(DEATH),
            *persona_aura(DEATH, trail=ORPHEUS, time=0.6, height=8), wait(0.25),
            *bolt("mamudo", DEATH, "Cursed Energy", 8, B, cast=("blood", 2), speed=70,
                  size=(5, 5, 8), time=1.0, stun=1.4, trail_color=DEATH), wait(0.5)]
    B["hit_mamudo"] += [visual("Cursed Energy", color=DEATH, amount=8, size=5, time=0.5,
                               projectile_tag="mamudo"),
                        hitbox(projectile_tag="mamudo", size=(11, 10, 11), damage=4, stun=1.5,
                               stun_anim=True, attack_type="Explosion")]
    S.append(skill("Mamudo", line, key=2, cooldown=11, branches=B,
                   tip="Thanatos' curse wave. Long stun, no launch: follow it up."))

    # 3: Shift (P3R's turn pass). Hands the turn on: awakening gauge, a small heal and a
    # short burst of speed.
    line = [anim([24, 17]), snd("speed", 5, 0.9), snd("bass", 4, 0.8),
            *persona_aura(MOON, trail=ORPHEUS, time=0.9, pos=(0, 0, -2), height=8),
            visual("Shine", color=MOON, amount=6, size=3, time=0.9),
            add_awakening(12), add_health(8),
            state("SpeedMultiplier", value=1.3, time=6), wait(0.6)]
    S.append(skill("Shift", line, key=3, cooldown=20, prop=dict(BASE),
                   tip="Shift: awakening gauge, a small heal and a short speed boost."))

    # 4: Cadenza (Orpheus + Apsaras). The fusion spell: it heals and raises accuracy and
    # evasion, which here is speed and jump for a while.
    line = [anim([1, 3]), *evoker(ORPHEUS, accent=MOON), snd("bass", 4, 0.7),
            *persona_aura(MOON, trail=ORPHEUS, time=1.1, pos=(0, 0, -2), height=9),
            visual("Shine", color=MOON, amount=10, size=3, time=1.1),
            visual("Circle Glow", color=MOON, size=6, alt_size=10, time=1.1,
                   position=(0, 0, 2), opacity=0.2, alt_opacity=0.9),
            add_health(22), state("SpeedMultiplier", value=1.15, time=8),
            state("JumpMultiplier", value=1.1, time=8), wait(0.8)]
    S.append(skill("Cadenza", line, key=4, cooldown=26,
                   tip="Cadenza: restore health and raise speed and jump for a while."))

    # R: Thanatos. Orpheus is torn apart as Thanatos comes out of him; the scythe reaps down
    # and the target is driven into the ground.
    B = {"reap": [snd("bone", 3, 1.0), snd("bass", 8, 0.9),
                  *trail(14, DEATH, size=5, alt=8, time=0.3, pos=(0, 0, 4), rot=(0, 90, 0)),
                  *persona_strike(DEATH, pos=(0, 0, 4), size=8, time=0.35),
                  hitbox(position=(0, 0, 4), size=(9, 8, 9), damage=8, stun=1.3,
                         stun_anim=True, branch_target="slam"),
                  wait(0.35)],
         "slam": slam_branch(down=55, ragdoll=1.2)}
    line = [anim([1, 2]), state("IFrame", time=0.7), snd("bass", 9, 1.0),
            *evoker(DEATH, accent=ORPHEUS),
            visual("Screen Color", color=DEATH, opacity=0.35, alt_opacity=1, time=0.9),
            *persona_aura(DEATH, trail=ORPHEUS, time=0.8, pos=(0, 0, -2), height=10),
            wait(0.4),
            velo(force=(0, 0, 50), time=0.2, track=True),
            *trail(6, DEATH, size=5, alt=8, time=0.3, pos=(0, 0, 4), rot=(0, 90, 0)),
            hitbox(position=(0, 0, 4), size=(8, 7, 9), damage=7, stun=1.0, stun_anim=True,
                   branch="reap"),
            wait(0.55)]
    S.append(skill("Thanatos", line, kind="SPECIAL", cooldown=16, branches=B,
                   tip="Thanatos: the scythe reaps a second time and drives the target down."))

    # Awakened 3: Armageddon (Helel + Satan). The ultimate Theurgy: flames over the arena.
    line = [anim([24, 17]), state("IFrame", time=1.0), snd("blood", 6, 1.0),
            snd("bass", 6, 1.0), screen(FLAME, 0.55, 1.0),
            *evoker(ORPHEUS, accent=FLAME),
            *persona_aura(MESSIAH, trail=FLAME, time=1.1, pos=(0, 0, -3), height=16),
            *telegraph(FLAME, pos=(0, 0, 9), size=20, time=0.9), wait(0.9),
            *aoe_pulse(FLAME, "Mass Hit", 14, size=(30, 26, 30), pos=(0, 0, 9), stun=1.6,
                       branch_target="launch", sound=("fire", 8)),
            screen((255, 255, 255), 0.6, 0.8), shake("Heavy", 0.6), wait(0.6)]
    S.append(skill("Armageddon", line, key=3, cooldown=34, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=26, fwd=12, ragdoll=1.4)},
                   tip="Awakened only. Armageddon: flames cover the whole arena."))

    S.append(awakening("Messiah", [1, 11], MESSIAH,
                       "Awaken Messiah: Orpheus is torn apart and Thanatos comes out of him; "
                       "faster, higher jump, Armageddon unlocked.",
                       speed=1.2, accent=ORPHEUS, sound=("fire", 6), summon="evoker",
                       figure=True))
    return S
