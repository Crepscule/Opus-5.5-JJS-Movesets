"""Ren Amamiya / Joker (Persona 5): dagger, gun, Arsene. Awakening: Satanael."""
from movesets.common import *

META = dict(
    slug="ren-amamiya", character="Ren Amamiya (Joker)", series="Persona 5 Royal",
    path="Games/Persona-5/Ren-Amamiya", base="Any",
    blurb="Phantom Thief style: dagger M1s, Eiha curses, Riot Gun, a grapple that ends in a "
          "slam, and a stealth ambush. Awakening calls Satanael.",
)

RED = (220, 20, 40)
CURSE = (150, 30, 210)
GUNFIRE = (255, 200, 90)
WHITE = (240, 240, 240)


def build():
    S = m1_chain([[19, 11], [19, 12], [19, 13], [19, 14]], WHITE, flash=RED,
                 dmg=(2, 2, 2.5, 4))
    S.append(dash("Phantom Slide", [19, 16], RED, force=80, cooldown=2.2))

    # 1: Eiha. Two curse bolts that leave a lingering curse burst.
    B = {}
    line = [anim([1, 3]), snd("blasts", 5, 0.8), wait(0.2),
            *bolt("eiha1", CURSE, "Cursed Energy", 5, B, cast=("blasts", 6), speed=70,
                  size=(4, 4, 6)),
            wait(0.25),
            *bolt("eiha2", CURSE, "Cursed Energy", 5, B, cast=("blasts", 7), speed=70,
                  size=(4, 4, 6)),
            wait(0.35)]
    S.append(skill("Eiha", line, key=1, cooldown=6, branches=B,
                   tip="Two curse bolts from Arsene."))

    # 2: Riot Gun. Four shots from the JJBA gunshot set.
    B, line = {}, [anim([15, 22])]
    for i in range(4):
        line += [visual("Sparks", color=GUNFIRE, size=2, time=0.15, position=(0, 0, 2)),
                 *bolt(f"riot{i}", GUNFIRE, "Star", 3, B, cast=("gunshot_punch", i), speed=140,
                       size=(2, 2, 4), time=0.8, stun=0.5),
                 wait(0.12)]
    line.append(wait(0.4))
    S.append(skill("Riot Gun", line, key=2, cooldown=10, branches=B,
                   tip="Four rapid gunshots."))

    # 3: Grappling Hook. Hook in, strike, slam the target down; user gets a follow-up kick.
    B = {"slam": [velo(force=(0, -40, 0), time=0.2, ragdoll=1.2, relative_from_branch=True)],
         "kick": [snd("strong_punches", 4, 1.0), wait(0.15),
                  *slash_hit(1, RED, 4, stun=0.8, snd_cat="swings_cloth"), add_awakening(3)]}
    line = [anim([19, 1]), snd("swings_cloth", 20, 0.8), wait(0.1),
            velo(force=(0, 22, 70), time=0.25, track=True),
            visual("Wind Streak", color=RED, size=3, time=0.4),
            wmesh(8, RED, size=4, alt_size=6, time=0.3),
            wait(0.1),
            hitbox(position=(0, 0, 5), size=(7, 7, 10), damage=8, stun=1.2, stun_anim=True,
                   branch="kick", branch_target="slam"),
            wait(0.5)]
    S.append(skill("Grappling Hook", line, key=3, cooldown=12, branches=B,
                   tip="Hook in, strike and slam the target down, then kick."))

    # 4: Baton Pass (base) / Megidolaon (awakened)
    line = [anim([24, 17]), snd("speed", 5, 0.8),
            visual("Circle Glow", color=RED, size=6, alt_size=9, time=0.8, opacity=0.2,
                   alt_opacity=1),
            add_awakening(12), add_health(8),
            state("SpeedMultiplier", value=1.3, time=6), wait(0.6)]
    S.append(skill("Baton Pass", line, key=4, cooldown=22, prop=dict(BASE),
                   tip="Pass the baton: gain awakening, small heal, short speed boost."))

    # R: Phantom Ambush
    B = {"launch": launch_branch(up=14, fwd=25)}
    line = [anim([19, 1]), snd("speed", 8, 0.8),
            visual("Visibility", opacity=1, alt_opacity=1, time=0.1),
            state("SpeedMultiplier", value=2.2, time=1.2),
            state("IFrame", time=0.9),
            velo(force=(0, 0, 60), time=0.5, track=True),
            wait(0.6),
            visual("Visibility", opacity=1, alt_opacity=0, time=0.1),
            snd("slashes", 14, 1.0), snd("shockwaves", 1, 0.8),
            wmesh(10, RED, size=5, alt_size=8, time=0.3),
            visual("Slash", color=RED, size=5, time=0.3, position=(0, 0, 3)),
            hitbox(position=(0, 0, 4), size=(9, 7, 9), damage=9, stun=1.2, stun_anim=True,
                   branch_target="launch"),
            wait(0.4)]
    S.append(skill("Phantom Ambush", line, kind="SPECIAL", cooldown=18, branches=B,
                   tip="Vanish, close the gap and reveal with a heavy ambush."))

    S.append(awakening("Satanael", [1, 11], RED,
                       "Awaken Satanael: faster, higher jump, Megidolaon unlocked.",
                       speed=1.25, sound=("lightning", 10)))

    line = [anim([1, 1]), state("IFrame", time=1.2),
            visual("Screen Color", color=RED, opacity=0.5, alt_opacity=1, time=1.2),
            *telegraph(RED, pos=(0, 0, 10), size=14, time=1.0), wait(1.0),
            *aoe_pulse(RED, "Sparks", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0,
                       sound=("blasts", 12)), wait(0.4),
            *aoe_pulse(CURSE, "Cursed Energy", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0,
                       sound=("blasts", 14)), wait(0.4),
            *aoe_pulse(RED, "Black Flash", 12, size=(32, 28, 32), pos=(0, 0, 10), stun=1.6,
                       branch_target="launch", sound=("shockwaves", 9)),
            wait(0.9)]
    S.append(skill("Megidolaon", line, key=4, cooldown=32, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=28, fwd=8, ragdoll=1.5)},
                   tip="Awakened only. Satanael's verdict in three waves."))
    return S
