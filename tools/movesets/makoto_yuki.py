"""Makoto Yuki (Persona 3): sword + Evoker, ice magic. Awakening: Thanatos Unleashed."""
from movesets.common import *

META = dict(
    slug="makoto-yuki", character="Makoto Yuki", series="Persona 3 Reload",
    path="Games/Persona-3/Makoto-Yuki", base="Any",
    blurb="Calm sword fighter with Bufu ice magic, Orpheus counters and the Messiah finisher.",
)

ICE = (120, 215, 255)
PALE = (200, 230, 255)


def build():
    S = m1_chain([[17, 13], [17, 14], [17, 15], [17, 16]], PALE, dmg=(2, 2, 3, 4.5))
    S.append(dash("Moonlit Step", [16, 6], ICE))

    S.append(skill("Bufula", [
        anim([1, 3]), wait(0.25),
        *bolt("bufula1", ICE, "Wedge", 4, speed=80, rot=(0, -12, 0)),
        *bolt("bufula2", ICE, "Wedge", 4, speed=80),
        *bolt("bufula3", ICE, "Wedge", 4, speed=80, rot=(0, 12, 0)),
        wait(0.5),
    ], key=1, cooldown=7, tip="Evoker shot: three ice shards in a spread."))

    S.append(skill("Bufudyne", [
        anim([1, 2]), wait(0.45),
        *aoe_pulse(ICE, "Star", 10, size=(24, 12, 24), pos=(0, 0, 10), stun=2.0),
        wait(0.6),
    ], key=2, cooldown=18, tip="Diamond Dust. Wide ice burst with a long freeze stun."))

    S.append(skill("Death's Edge", [
        anim([17, 3]), wait(0.2),
        velo(force=(0, 0, 55), time=0.15, track=True),
        visual("Cursed Energy", color=(60, 70, 150), size=3, time=0.4, position=(0, 0, 3)),
        hitbox(position=(0, 0, 4), size=(7, 6, 8), damage=11, stun=1.0, stun_anim=True,
               branch_target="launch"),
        wait(0.55),
    ], key=3, cooldown=11, tip="Thanatos-backed heavy slash that launches.",
        branches={"launch": launch_branch(up=16, fwd=30)}))

    S.append(skill("Dia", [
        anim([24, 150]),
        visual("Shine", color=ICE, amount=8, size=3, time=1.0),
        add_health(20), wait(0.8),
    ], key=4, cooldown=28, prop=dict(HIDE_IN_AWAKENING), tip="Moonlight mending: heal."))

    S.append(skill("Orpheus' Mirror", [
        anim([13, 4]),
        counter(attack_type2="Melee,Bullet,Explosion", time=1.2, stun=2.0,
                branch="riposte", branch_target="launch"),
        wait(1.2), wait(0.4),
    ], kind="SPECIAL", cooldown=16,
        tip="Counter stance. A successful counter ices the attacker and grants awakening.",
        branches={
            "riposte": [visual("Star", color=ICE, amount=6, size=4, time=0.4),
                        add_awakening(6),
                        hitbox(position=(0, 0, 3), size=(10, 8, 10), damage=8, stun=1.2,
                               stun_anim=True, branch_target="launch")],
            "launch": launch_branch(up=12, fwd=20),
        }))

    S.append(awakening("Thanatos Unleashed", [1, 11], PALE,
                       "Awaken Thanatos: faster, higher jump, Armageddon unlocked.",
                       duration=40, speed=1.2))

    S.append(skill("Armageddon", [
        anim([1, 1]), state("IFrame", time=1.2),
        visual("Screen Color", color=PALE, opacity=0.5, alt_opacity=1, time=1.2),
        wait(1.0),
        *aoe_pulse(ICE, "Star", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0),
        wait(0.4),
        *aoe_pulse(PALE, "Sparks", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0),
        wait(0.4),
        *aoe_pulse(PALE, "Black Flash", 12, size=(32, 28, 32), pos=(0, 0, 10), stun=1.6,
                   branch_target="launch"),
        wait(0.9),
    ], key=4, cooldown=32, prop=dict(AWAKENED_ONLY),
        tip="Awakened only. Messiah's judgement in three waves.",
        branches={"launch": launch_branch(up=28, fwd=8, ragdoll=1.5)}))
    return S
