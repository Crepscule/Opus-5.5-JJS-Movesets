"""Makoto Yuki (Persona 3): sword + Evoker, ice magic. Awakening: Thanatos Unleashed."""
from movesets.common import *

META = dict(
    slug="makoto-yuki", character="Makoto Yuki", series="Persona 3 Reload",
    path="Games/Persona-3/Makoto-Yuki", base="Any",
    blurb="Calm sword fighter with Bufu ice magic, a Death's Edge reap combo, an Orpheus "
          "counter and the Armageddon finisher.",
)

ICE = (120, 215, 255)
PALE = (200, 230, 255)
DEEP = (60, 70, 150)


def build():
    S = m1_chain([[17, 13], [17, 14], [17, 15], [17, 16]], PALE, swing="swings_cloth",
                 hit="metal", flash=ICE, dmg=(2, 2, 3, 4.5))
    S.append(dash("Moonlit Step", [16, 6], ICE))

    # 1: Bufula. Three ice shards in a spread; each shard bursts into crystals on impact.
    B = {}
    line = [anim([1, 3]), snd("ice", 0, 0.9), wait(0.25),
            *bolt("bufula1", ICE, "Wedge", 4, B, cast=("ice", 1), speed=80, rot=(0, -12, 0)),
            *bolt("bufula2", ICE, "Wedge", 4, B, cast=("ice", 2), speed=80),
            *bolt("bufula3", ICE, "Wedge", 4, B, cast=("ice", 3), speed=80, rot=(0, 12, 0)),
            wait(0.5)]
    for t in ("bufula1", "bufula2", "bufula3"):
        B[f"hit_{t}"] = impact(t, ICE, cat="ice", i=4, fx="Star")
    S.append(skill("Bufula", line, key=1, cooldown=7, branches=B,
                   tip="Evoker shot: three ice shards in a spread."))

    # 2: Bufudyne. Telegraphed diamond dust.
    line = [anim([1, 2]), snd("ice", 6, 0.8), *telegraph(ICE, pos=(0, 0, 10), size=12),
            wait(0.5),
            *aoe_pulse(ICE, "Star", 10, size=(24, 12, 24), pos=(0, 0, 10), stun=2.0,
                       sound=("ice", 8)),
            snd("debris", 4, 0.8), wait(0.5)]
    S.append(skill("Bufudyne", line, key=2, cooldown=18,
                   tip="Diamond Dust. Telegraphed ice burst with a long freeze stun."))

    # 3: Death's Edge. A heavy slash; on hit, Thanatos reaps with a second launching strike.
    B = {"reap": [
        snd("bass", 3, 0.9), snd("unsheath", 14, 0.8),
        visual("Cursed Energy", color=DEEP, amount=6, size=4, time=0.5, position=(0, 0, 3)),
        wait(0.25),
        *slash_hit(0, DEEP, 6, stun=1.0, snd_cat="slashes", branch_target="launch"),
        visual("Shake Medium", time=0.2), wait(0.3)],
        "launch": launch_branch(up=16, fwd=30)}
    line = [anim([17, 3]), snd("unsheath", 6, 0.9), wait(0.2),
            velo(force=(0, 0, 55), time=0.15, track=True),
            visual("Cursed Energy", color=DEEP, size=3, time=0.4, position=(0, 0, 3)),
            wmesh(4, DEEP, size=4, alt_size=6, time=0.3),
            hitbox(position=(0, 0, 4), size=(7, 6, 8), damage=7, stun=1.2, stun_anim=True,
                   branch="reap"),
            wait(0.55)]
    S.append(skill("Death's Edge", line, key=3, cooldown=11, branches=B,
                   tip="Heavy slash. On hit, Thanatos follows with a second launching strike."))

    # 4: Dia (base) / Armageddon (awakened)
    line = [anim([24, 150]), snd("bass", 4, 0.7),
            visual("Shine", color=ICE, amount=8, size=3, time=1.0),
            visual("Circle Glow", color=ICE, size=5, alt_size=8, time=0.9, opacity=0.2,
                   alt_opacity=1),
            add_health(20), wait(0.8)]
    S.append(skill("Dia", line, key=4, cooldown=28, prop=dict(BASE),
                   tip="Moonlight mending: heal."))

    # R: Orpheus' Mirror counter
    B = {"riposte": [snd("clashes", 0, 1.0),
                     visual("Star", color=ICE, amount=6, size=4, time=0.4),
                     orb(ICE, 2, 7, time=0.4, pos=(0, 0, 3)),
                     add_awakening(6),
                     hitbox(position=(0, 0, 3), size=(10, 8, 10), damage=8, stun=1.2,
                            stun_anim=True, branch_target="launch")],
         "launch": launch_branch(up=12, fwd=20)}
    line = [anim([13, 4]), snd("quickdraw", 0, 0.7),
            counter(attack_type2="Melee,Bullet,Explosion", time=1.2, stun=2.0,
                    branch="riposte", branch_target="launch"),
            wait(1.2), wait(0.4)]
    S.append(skill("Orpheus' Mirror", line, kind="SPECIAL", cooldown=16, branches=B,
                   tip="Counter stance. A successful counter ices the attacker and grants awakening."))

    S.append(awakening("Thanatos Unleashed", [1, 11], PALE,
                       "Awaken Thanatos: faster, higher jump, Armageddon unlocked.",
                       speed=1.2, sound=("lightning", 8)))

    line = [anim([1, 1]), state("IFrame", time=1.2),
            visual("Screen Color", color=PALE, opacity=0.5, alt_opacity=1, time=1.2),
            *telegraph(PALE, pos=(0, 0, 10), size=14, time=1.0), wait(1.0),
            *aoe_pulse(ICE, "Star", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0,
                       sound=("ice", 10)), wait(0.4),
            *aoe_pulse(PALE, "Sparks", 7, size=(28, 24, 28), pos=(0, 0, 10), stun=1.0,
                       sound=("blasts", 8)), wait(0.4),
            *aoe_pulse(PALE, "Black Flash", 12, size=(32, 28, 32), pos=(0, 0, 10), stun=1.6,
                       branch_target="launch", sound=("shockwaves", 7)),
            wait(0.9)]
    S.append(skill("Armageddon", line, key=4, cooldown=32, prop=dict(EMPOWERED),
                   branches={"launch": launch_branch(up=28, fwd=8, ragdoll=1.5)},
                   tip="Awakened only. Messiah's judgement in three waves."))
    return S
