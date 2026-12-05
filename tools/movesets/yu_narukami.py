"""Yu Narukami (Persona 4): katana + Izanagi lightning. Awakening: Magatsu-Izanagi."""
from movesets.common import *

META = dict(
    slug="yu-narukami", character="Yu Narukami", series="Persona 4 Golden",
    path="Games/Persona-4/Yu-Narukami", base="Any",
    blurb="Katana pressure and Zio lightning. Awakening calls Magatsu-Izanagi and unlocks Myriad Truths.",
)

YELLOW = (255, 225, 70)
STEEL = (225, 235, 255)
CRIMSON = (255, 50, 50)


def build():
    S = m1_chain([[13, 18], [13, 19], [13, 20], [13, 21]], STEEL)
    S.append(dash("Sukukaja Step", [13, 22], YELLOW))

    S.append(skill("Zio", [
        anim([1, 3]), wait(0.25),
        *bolt("zio", YELLOW, "Weak Lightning", 6, speed=95, size=(3, 3, 6)),
        wait(0.45),
    ], key=1, cooldown=6, tip="Izanagi lightning bolt. Fast, long range."))

    S.append(skill("Swift Strike", [
        anim([13, 1]), wait(0.12),
        velo(force=(0, 0, 80), time=0.18, track=True),
        visual("Whirl Slash", color=STEEL, size=3, time=0.3, position=(0, 0, 3)),
        hitbox(position=(0, 0, 5), size=(7, 6, 10), damage=9, stun=0.8, stun_anim=True,
               branch_target="launch"),
        wait(0.5),
    ], key=2, cooldown=10, tip="Gap-closing katana rush that launches.",
        branches={"launch": launch_branch(up=14, fwd=28)}))

    S.append(skill("Ziodyne", [
        anim([1, 6]), wait(0.5),
        visual("Weak Lightning", color=YELLOW, amount=10, size=6, time=0.5, position=(0, 0, 10)),
        visual("Shake Heavy", time=0.3),
        hitbox(position=(0, 0, 10), size=(14, 40, 14), damage=12, stun=1.2, stun_anim=True,
               attack_type="Explosion", branch_target="launch"),
        wait(0.6),
    ], key=3, cooldown=16, tip="Izanagi calls a lightning pillar ahead of you.",
        branches={"launch": launch_branch(up=25, fwd=5)}))

    S.append(skill("Bond Surge", [
        anim([24, 17]),
        visual("Circle Glow", color=YELLOW, size=6, alt_size=9, time=0.8, opacity=0.2, alt_opacity=1),
        add_health(15), add_awakening(8),
        state("SpeedMultiplier", value=1.25, time=8),
        wait(0.6),
    ], key=4, cooldown=25, prop=dict(HIDE_IN_AWAKENING),
        tip="Social Link power: heal, gain awakening, short speed boost."))

    S.append(skill("Rapid Slash", [
        anim([13, 16]),
        *([velo(force=(0, 0, 45), time=0.12, track=True), wait(0.1),
           visual("Slash", color=STEEL, size=3, time=0.2, position=(0, 0, 3), rotation=(0, 0, 40)),
           hitbox(position=(0, 0, 4), size=(7, 6, 7), damage=3, stun=0.5, stun_anim=True),
           wait(0.12)] * 2),
        velo(force=(0, 0, 45), time=0.12, track=True), wait(0.1),
        visual("Slash", color=YELLOW, size=4, time=0.3, position=(0, 0, 3), rotation=(0, 0, -40)),
        hitbox(position=(0, 0, 4), size=(8, 6, 8), damage=5, stun=0.8, stun_anim=True,
               branch_target="launch"),
        wait(0.4),
    ], kind="SPECIAL", cooldown=14, tip="Three-hit katana flurry that ends in a launcher.",
        branches={"launch": launch_branch()}))

    S.append(awakening("Magatsu-Izanagi", [1, 11], CRIMSON,
                       "Awaken Magatsu-Izanagi: faster, higher jump, Myriad Truths unlocked.",
                       duration=40, speed=1.25))

    S.append(skill("Myriad Truths", [
        anim([13, 11]), state("IFrame", time=1.0),
        visual("Screen Color", color=CRIMSON, opacity=0.5, alt_opacity=1, time=1.0),
        wait(0.8),
        *aoe_pulse(CRIMSON, "Sparks", 6, size=(26, 24, 26), pos=(0, 0, 10), stun=0.9),
        wait(0.35),
        *aoe_pulse(YELLOW, "Weak Lightning", 6, size=(26, 24, 26), pos=(0, 0, 10), stun=0.9),
        wait(0.35),
        *aoe_pulse(CRIMSON, "Black Flash", 10, size=(28, 26, 28), pos=(0, 0, 10), stun=1.5,
                   branch_target="launch"),
        wait(0.8),
    ], key=4, cooldown=30, prop=dict(AWAKENED_ONLY),
        tip="Awakened only. Magatsu-Izanagi unleashes three slashes of truth.",
        branches={"launch": launch_branch(up=30, fwd=10, ragdoll=1.5)}))
    return S
