"""Ren Amamiya / Joker (Persona 5): dagger, gun, Arsene. Awakening: Satanael."""
from movesets.common import *

META = dict(
    slug="ren-amamiya", character="Ren Amamiya (Joker)", series="Persona 5 Royal",
    path="Games/Persona-5/Ren-Amamiya", base="Any",
    blurb="Phantom Thief style: dagger M1s, Eiha curses, Riot Gun, grappling hook and a stealth ambush.",
)

RED = (220, 20, 40)
CURSE = (150, 30, 210)
GUNFIRE = (255, 200, 90)


def build():
    S = m1_chain([[19, 11], [19, 12], [19, 13], [19, 14]], (240, 240, 240), dmg=(2, 2, 2.5, 4))
    S.append(dash("Phantom Slide", [19, 16], RED, force=80, cooldown=2.2))

    S.append(skill("Eiha", [
        anim([1, 3]), wait(0.2),
        *bolt("eiha1", CURSE, "Cursed Energy", 5, speed=70, size=(4, 4, 6)),
        wait(0.25),
        *bolt("eiha2", CURSE, "Cursed Energy", 5, speed=70, size=(4, 4, 6)),
        wait(0.35),
    ], key=1, cooldown=6, tip="Two curse bolts from Arsene."))

    S.append(skill("Riot Gun", [
        anim([15, 22]),
        *[n for i in range(4) for n in (
            visual("Sparks", color=GUNFIRE, size=2, time=0.15, position=(0, 0, 2)),
            *bolt(f"riot{i}", GUNFIRE, "Star", 3, speed=140, size=(2, 2, 4), time=0.8, stun=0.5),
            wait(0.12))],
        wait(0.4),
    ], key=2, cooldown=10, tip="Four rapid gunshots."))

    S.append(skill("Grappling Hook", [
        anim([19, 1]), wait(0.1),
        velo(force=(0, 22, 70), time=0.25, track=True),
        visual("Wind Streak", color=RED, size=3, time=0.4),
        wait(0.1),
        hitbox(position=(0, 0, 5), size=(7, 7, 10), damage=8, stun=1.0, stun_anim=True,
               branch_target="slam"),
        wait(0.5),
    ], key=3, cooldown=12, tip="Hook in, strike, and slam the target down.",
        branches={"slam": [velo(force=(0, -40, 0), time=0.2, ragdoll=1.2,
                                relative_from_branch=True)]}))

    S.append(skill("Baton Pass", [
        anim([24, 17]),
        visual("Circle Glow", color=RED, size=6, alt_size=9, time=0.8, opacity=0.2, alt_opacity=1),
        add_awakening(12), add_health(8),
        state("SpeedMultiplier", value=1.3, time=6),
        wait(0.6),
    ], key=4, cooldown=22, prop=dict(HIDE_IN_AWAKENING),
        tip="Pass the baton: gain awakening, small heal, short speed boost."))

    S.append(skill("Phantom Ambush", [
        anim([19, 1]),
        visual("Visibility", opacity=1, alt_opacity=1, time=0.1),
        state("SpeedMultiplier", value=2.2, time=1.2),
        state("IFrame", time=0.9),
        velo(force=(0, 0, 60), time=0.5, track=True),
        wait(0.6),
        visual("Visibility", opacity=1, alt_opacity=0, time=0.1),
        visual("Slash", color=RED, size=5, time=0.3, position=(0, 0, 3)),
        hitbox(position=(0, 0, 4), size=(9, 7, 9), damage=9, stun=1.2, stun_anim=True,
               branch_target="launch"),
        wait(0.4),
    ], kind="SPECIAL", cooldown=18, tip="Vanish, close the gap and reveal with a heavy ambush.",
        branches={"launch": launch_branch(up=14, fwd=25)}))

    S.append(awakening("Satanael", [1, 11], RED,
                       "Awaken Satanael: faster, higher jump, Megidolaon unlocked.",
                       duration=40, speed=1.25))

    S.append(skill("Megidolaon", [
        anim([1, 1]), state("IFrame", time=1.2),
        visual("Screen Color", color=RED, opacity=0.5, alt_opacity=1, time=1.2),
        wait(1.0),
        *aoe_pulse(RED, "Sparks", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0),
        wait(0.4),
        *aoe_pulse(CURSE, "Cursed Energy", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0),
        wait(0.4),
        *aoe_pulse(RED, "Black Flash", 12, size=(32, 28, 32), pos=(0, 0, 10), stun=1.6,
                   branch_target="launch"),
        wait(0.9),
    ], key=4, cooldown=32, prop=dict(AWAKENED_ONLY),
        tip="Awakened only. Satanael's verdict in three waves.",
        branches={"launch": launch_branch(up=28, fwd=8, ragdoll=1.5)}))
    return S
