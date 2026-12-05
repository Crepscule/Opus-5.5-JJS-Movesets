"""Yu Narukami (Persona 4): katana + Izanagi lightning. Awakening: Magatsu-Izanagi."""
from movesets.common import *

META = dict(
    slug="yu-narukami", character="Yu Narukami", series="Persona 4 Golden",
    path="Games/Persona-4/Yu-Narukami", base="Any",
    blurb="Katana pressure and Zio lightning. Swift Strike chains into a combo on hit; "
          "awakening calls Magatsu-Izanagi and unlocks Myriad Truths.",
)

YELLOW = (255, 225, 70)
STEEL = (225, 235, 255)
CRIMSON = (255, 50, 50)


def build():
    S = m1_chain([[13, 18], [13, 19], [13, 20], [13, 21]], STEEL, flash=YELLOW)
    S.append(dash("Sukukaja Step", [13, 22], YELLOW))

    # 1: Zio. Bolt that shocks a small area on impact.
    B = {}
    line = [anim([1, 3]), wait(0.25),
            *bolt("zio", YELLOW, "Weak Lightning", 6, B, cast=("lightning", 3), speed=95,
                  size=(3, 3, 6)),
            wait(0.45)]
    B["hit_zio"] += [snd("lightning", 9, 0.9),
                     hitbox(projectile_tag="zio", position=(0, 0, 0), size=(12, 10, 12),
                            damage=2, stun=0.7, stun_anim=True, attack_type="Explosion")]
    S.append(skill("Zio", line, key=1, cooldown=6, branches=B,
                   tip="Izanagi lightning bolt. Shocks nearby enemies on impact."))

    # 2: Swift Strike. On hit it continues into a three-slash combo with a launcher.
    B = {"follow": [
        anim([13, 16]), snd("lightning", 12, 0.8), wait(0.1),
        *slash_hit(0, STEEL, 2.5), wait(0.12),
        *slash_hit(1, STEEL, 2.5), wait(0.12),
        *slash_hit(2, YELLOW, 4, stun=0.9, branch_target="launch"),
        visual("Weak Lightning", color=YELLOW, amount=4, size=3, time=0.3, position=(0, 0, 4)),
        wait(0.3)],
        "launch": launch_branch(up=14, fwd=28)}
    line = [anim([13, 1]), snd("unsheath", 0, 0.9), wait(0.12),
            velo(force=(0, 0, 80), time=0.18, track=True),
            wmesh(0, STEEL, size=4, alt_size=6, time=0.3),
            visual("Whirl Slash", color=STEEL, size=3, time=0.3, position=(0, 0, 3)),
            hitbox(position=(0, 0, 5), size=(7, 6, 10), damage=7, stun=1.4, stun_anim=True,
                   branch="follow"),
            wait(0.5)]
    S.append(skill("Swift Strike", line, key=2, cooldown=10, branches=B,
                   tip="Katana rush. If it connects, Yu follows up with a three-hit combo."))

    # 3: Ziodyne. Telegraphed pillar of lightning.
    line = [anim([1, 6]), snd("lightning", 5, 0.8), *telegraph(YELLOW, pos=(0, 0, 10)),
            wait(0.55),
            visual("Weak Lightning", color=YELLOW, amount=10, size=6, time=0.5, position=(0, 0, 10)),
            visual("Shake Heavy", time=0.3),
            *aoe_pulse(YELLOW, "Weak Lightning", 12, size=(14, 40, 14), pos=(0, 0, 10), stun=1.2,
                       branch_target="launch", sound=("lightning", 14)),
            wait(0.5)]
    S.append(skill("Ziodyne", line, key=3, cooldown=16,
                   branches={"launch": launch_branch(up=25, fwd=5)},
                   tip="Izanagi calls a telegraphed lightning pillar ahead of you."))

    # 4: Bond Surge (base) / Myriad Truths (awakened)
    line = [anim([24, 17]), snd("bass", 2, 0.8),
            visual("Circle Glow", color=YELLOW, size=6, alt_size=9, time=0.8, opacity=0.2,
                   alt_opacity=1),
            visual("Shine", color=YELLOW, amount=8, size=2, time=1.0),
            add_health(15), add_awakening(8),
            state("SpeedMultiplier", value=1.25, time=8), wait(0.6)]
    S.append(skill("Bond Surge", line, key=4, cooldown=25, prop=dict(BASE),
                   tip="Social Link power: heal, gain awakening, short speed boost."))

    # R: Rapid Slash
    line = [anim([13, 16])]
    for i in range(2):
        line += [velo(force=(0, 0, 45), time=0.12, track=True), wait(0.1),
                 *slash_hit(i, STEEL, 3, stun=0.5), wait(0.12)]
    line += [velo(force=(0, 0, 45), time=0.12, track=True), wait(0.1),
             *slash_hit(2, YELLOW, 5, stun=0.8, branch_target="launch"), wait(0.4)]
    S.append(skill("Rapid Slash", line, kind="SPECIAL", cooldown=14,
                   branches={"launch": launch_branch()},
                   tip="Three-hit katana flurry that ends in a launcher."))

    S.append(awakening("Magatsu-Izanagi", [1, 11], CRIMSON,
                       "Awaken Magatsu-Izanagi: faster, higher jump, Myriad Truths unlocked.",
                       speed=1.25, sound=("lightning", 6)))

    line = [anim([13, 11]), state("IFrame", time=1.0),
            visual("Screen Color", color=CRIMSON, opacity=0.5, alt_opacity=1, time=1.0),
            *telegraph(CRIMSON, pos=(0, 0, 10), size=14, time=0.8), wait(0.8),
            *aoe_pulse(CRIMSON, "Sparks", 6, size=(26, 24, 26), pos=(0, 0, 10), stun=0.9,
                       sound=("blasts", 3)), wait(0.35),
            *aoe_pulse(YELLOW, "Weak Lightning", 6, size=(26, 24, 26), pos=(0, 0, 10), stun=0.9,
                       sound=("lightning", 20)), wait(0.35),
            *aoe_pulse(CRIMSON, "Black Flash", 10, size=(28, 26, 28), pos=(0, 0, 10), stun=1.5,
                       branch_target="launch", sound=("shockwaves", 5)),
            wait(0.8)]
    S.append(skill("Myriad Truths", line, key=4, cooldown=30, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=30, fwd=10, ragdoll=1.5)},
                   tip="Awakened only. Magatsu-Izanagi unleashes three slashes of truth."))
    return S
