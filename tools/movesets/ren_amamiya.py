"""Ren Amamiya (Joker), Persona 5 Royal.

Joker's kit is his Super Smash Bros. Ultimate moveset, the one fighting-game Joker: the
three-hit knife, Gun, Eiha, Grappling Hook, Rebel's Guard and the All-Out Attack. Arsene
(the Rebellion Gauge) swaps every special for its upgraded version: Gun, Eigaon, Wings of
Rebellion and Tetrakarn / Makarakarn. No Black Flash. Analysis: docs/MOVESET-ANALYSIS.md.
"""
from movesets.common import *

META = dict(
    slug="ren-amamiya", character="Ren Amamiya (Joker)", series="Persona 5 Royal",
    path="Games/Persona-5/Ren-Amamiya", base="Any",
    blurb="Joker's Smash kit: knife, Gun, Eiha, Grappling Hook, Rebel's Guard and the "
          "All-Out Attack. Arsene answers the Rebellion Gauge and every special becomes its "
          "Arsene version: Eigaon, Wings of Rebellion, Tetrakarn / Makarakarn.",
)

RED = (220, 20, 40)
CURSE = (150, 30, 210)
ARSENE = (80, 150, 255)
GUNFIRE = (255, 200, 90)
WHITE = (240, 240, 240)


def build():
    # M1: the three-hit knife (inward slash, backhand stab, outward slash) and the hook
    # kick that closes it.
    S = m1_chain([[19, 11], [19, 12], [19, 13], [19, 14]], WHITE, spark_color=RED,
                 swing="slashes", hit="stabs")

    # Dash: the dash attack, a roundhouse kick into a spinning side kick.
    B = {"hit": hit_branch("metal", 2, 0.7, spark_color=RED),
         "launch": launch_branch(up=16, fwd=22)}
    line = [anim([19, 16]), snd("speed", 3, 0.8), *blade("slashes", 5, 0.6),
            state("IFrame", time=0.2),
            velo(force=(0, 0, 90), time=0.25, track=True), wait(0.15),
            *trail(2, RED, size=3, alt=5, rot=(0, 0, 90)),
            hitbox(position=(0, 0, 4), size=(7, 6, 9), damage=2, stun=0.3, stun_anim=True,
                   branch="hit"), wait(0.12),
            snd("strong_punches", 4, 0.7),
            hitbox(position=(0, 0, 4), size=(8, 6, 9), damage=6, stun=0.9, stun_anim=True,
                   branch="hit", branch_target="launch"),
            wait(0.4)]
    S.append(skill("Dash Attack", line, kind="CHASE", cooldown=4, branches=B,
                   tip="Two-hit dash attack; the second kick launches."))

    # 1: Gun. Tap to fire, hold to keep firing: fast shots that make far range safe, which
    # is half of how Joker plays.
    B, line = {}, [anim([15, 22]), snd("gunshot_punch", 0, 0.9)]
    for i in range(3):
        line += [*muzzle(GUNFIRE, i), *bolt(f"gun{i}", GUNFIRE, "Star", 3, B,
                                            cast=("gunshot_punch", i + 1), speed=155,
                                            size=(2, 2, 7), time=0.45, stun=0.35,
                                            trail_color=GUNFIRE),
                 wait(0.12)]
    line.append(wait(0.3))
    S.append(skill("Gun", line, key=1, cooldown=7, branches=B,
                   tip="Three quick shots. Safe at range, weak up close."))

    # 2: Eiha. The curse keeps burning after it lands, which is what makes it a tool for
    # conditioning a shield rather than a damage move.
    B = {}
    line = [anim([1, 3]), *card_cut(ARSENE), snd("blasts", 5, 0.8),
            *persona_aura(ARSENE, trail=CURSE, time=0.5, height=6), wait(0.2),
            *bolt("eiha", CURSE, "Cursed Energy", 6, B, cast=("blasts", 6), speed=60,
                  size=(4, 4, 8), time=1.2, trail_color=ARSENE), wait(0.4)]
    B["hit_eiha"] += [visual("Cursed Energy", color=CURSE, amount=6, size=4, time=0.4,
                             projectile_tag="eiha"),
                      hitbox(projectile_tag="eiha", size=(10, 8, 10), damage=3, stun=1.0,
                             stun_anim=True, attack_type="Explosion"), wait(0.2),
                      hitbox(projectile_tag="eiha", size=(9, 7, 9), damage=2, stun=0.4,
                             stun_anim=True, attack_type="Explosion")]
    S.append(skill("Eiha", line, key=2, cooldown=8, branches=B,
                   tip="Curse bolt. The curse keeps burning after the hit."))

    # 3: Grappling Hook. The tether: it pulls Joker up and forward, and catching an
    # opponent with the hook drags them up behind him.
    B = {"hook": [snd("quickdraw", 3, 0.9), *blade("metal", 4, 0.8),
                  hitbox(position=(0, 3, 3), size=(6, 6, 6), damage=6, stun=1.1,
                         stun_anim=True, branch_target="launch"),
                  add_awakening(2)],
         "launch": launch_branch(up=22, fwd=6)}
    line = [anim([19, 17]), snd("quickdraw", 0, 0.8),
            state("SpeedMultiplier", value=1.6, time=0.5),
            velo(force=(0, 60, 65), time=0.4, track=True),
            *trail(6, WHITE, size=3, alt=5, rot=(0, 0, 90)),
            visual("Wind Streak", color=WHITE, size=2, time=0.4),
            hitbox(position=(0, 3, 3), size=(6, 6, 6), damage=3, stun=0.4, stun_anim=True,
                   branch="hook"),
            wait(0.5)]
    S.append(skill("Grappling Hook", line, key=3, cooldown=9, branches=B,
                   tip="Tether up and forward. Catching an opponent drags them up with you."))

    # 4: Rebel's Guard. The stance: damage taken feeds the Rebellion Gauge, and a caught
    # attack is answered with a backhand that launches.
    B = {"rebel": [snd("clashes", 0, 1.0), *blade("metal", 6, 0.9),
                   visual("Sparks", color=RED, amount=6, size=3, time=0.3,
                          position=(0, 2, 3)),
                   *persona_aura(ARSENE, trail=CURSE, time=0.5, height=6),
                   hitbox(position=(0, 0, 3), size=(10, 8, 10), damage=3, stun=0.9,
                          stun_anim=True, branch_target="launch"),
                   add_awakening(18)],
         "launch": launch_branch(up=14, fwd=16)}
    line = [anim([19, 18]), snd("quickdraw", 2, 0.6),
            counter(attack_type2="Melee,Bullet,Explosion", time=1.4, stun=1.6,
                    branch="rebel", branch_target="launch"),
            visual("Overlay", color=RED, opacity=0.25, alt_opacity=1, time=1.0),
            visual("Shine", color=CURSE, amount=4, size=2, time=1.0),
            wait(1.2), wait(0.4)]
    S.append(skill("Rebel's Guard", line, key=4, cooldown=11, branches=B,
                   tip="Counter stance. Feeds the Rebellion Gauge; a caught hit is answered."))

    # R: All-Out Attack. "Ravage them!": Joker rushes in, the Thieves pile on and the
    # finisher takes the stock.
    B = {"hit": hit_branch("strong_punches", 6, 0.6, spark_color=RED),
         "launch": launch_branch(up=26, fwd=14, ragdoll=1.4)}
    line = [anim([19, 11]), state("IFrame", time=0.6), snd("speed", 8, 0.9),
            screen(RED, 0.35, 0.6), *card_cut(ARSENE, accent=RED),
            state("SpeedMultiplier", value=1.5, time=0.6),
            velo(force=(0, 0, 110), time=0.3, track=True),
            *trail(0, RED, size=5, alt=8, time=0.3),
            hitbox(position=(0, 0, 5), size=(9, 8, 12), damage=6, stun=0.8, stun_anim=True,
                   branch="hit"),
            wait(0.3),
            snd("blasts", 10, 1.0), snd("shockwaves", 2, 0.9),
            screen((255, 255, 255), 0.7, 0.4),
            *persona_aura(ARSENE, trail=RED, time=0.8, height=12),
            visual("Mass Hit", color=RED, amount=10, size=5, time=0.5, position=(0, 0, 6)),
            *aoe_pulse(RED, "Blood", 14, size=(26, 24, 26), pos=(0, 0, 6), stun=1.6,
                       branch_target="launch", sound=("shockwaves", 4)),
            shake("Heavy", 0.6), wait(0.7)]
    S.append(skill("All-Out Attack", line, kind="SPECIAL", cooldown=26, branches=B,
                   tip="Ravage them: a rush that ends in the Thieves' finisher."))

    # Awakened 2: Eigaon. Faster, further, and it bursts on contact.
    B = {}
    line = [anim([1, 3]), *card_cut(ARSENE, accent=CURSE), snd("blasts", 8, 1.0),
            *persona_aura(ARSENE, trail=CURSE, time=0.7, height=9), wait(0.15)]
    for i, rot in enumerate(((0, -6, 0), (0, 0, 0), (0, 6, 0))):
        line += [*bolt(f"eigaon{i}", CURSE, "Cursed Energy", 6, B, cast=("blasts", 9 + i),
                       speed=95, size=(5, 5, 9), time=0.9, rot=rot, trail_color=ARSENE)]
    line.append(wait(0.5))
    S.append(skill("Eigaon", line, key=2, cooldown=14, prop=dict(EMPOWERED), branches=B,
                   tip="Awakened only. Eigaon: three fast bursts that explode on contact."))

    # Awakened 3: Wings of Rebellion. No hitbox at all: it is how Joker gets back, with a
    # long stretch of invincibility on the way up.
    line = [anim([19, 17]), snd("speed", 6, 1.0), snd("bass", 2, 0.8),
            *persona_aura(ARSENE, trail=CURSE, time=0.8, pos=(0, 0, -2), height=9),
            state("IFrame", time=0.8),
            state("SpeedMultiplier", value=1.8, time=0.6),
            velo(force=(0, 110, 40), time=0.5, track=True),
            visual("Afterimage2", color=CURSE, time=0.7),
            visual("Wind Expand", color=ARSENE, size=3, alt_size=7, time=0.6),
            wait(0.6)]
    S.append(skill("Wings of Rebellion", line, key=3, cooldown=13, prop=dict(EMPOWERED),
                   tip="Awakened only. Arsene's wings: a long invincible rise."))

    # Awakened 4: Tetrakarn / Makarakarn. Arsene's counters: the melee one strikes back
    # hard, the projectile one sends it back.
    B = {"tetra": [snd("clashes", 3, 1.0), snd("bass", 5, 1.0),
                   visual("Screen Color", color=ARSENE, opacity=0.35, alt_opacity=1,
                          time=0.5),
                   *persona_aura(ARSENE, trail=RED, time=0.6, height=10),
                   *persona_strike(RED, pos=(0, 0, 4), size=8, time=0.35),
                   hitbox(position=(0, 0, 4), size=(12, 10, 12), damage=12, stun=1.5,
                          stun_anim=True, branch_target="launch"),
                   add_awakening(4)],
         "launch": launch_branch(up=18, fwd=22)}
    line = [anim([19, 18]), snd("quickdraw", 4, 0.7),
            counter(attack_type2="Melee,Bullet,Explosion", time=1.8, stun=1.6,
                    branch="tetra", branch_target="launch"),
            visual("Overlay", color=ARSENE, opacity=0.3, alt_opacity=1, time=1.2),
            visual("Wind Ring", color=CURSE, size=4, alt_size=9, time=1.2,
                   position=(0, 0, 0)),
            wait(1.6), wait(0.4)]
    S.append(skill("Tetrakarn / Makarakarn", line, key=4, cooldown=22, prop=dict(EMPOWERED),
                   branches=B,
                   tip="Awakened only. Arsene counters melee and reflects projectiles."))

    S.append(awakening("Arsene", [1, 11], ARSENE,
                       "Arsene answers the Rebellion Gauge: faster, higher jump; Gun, Eiha, "
                       "Grappling Hook and Rebel's Guard all become their Arsene versions.",
                       speed=1.2, accent=CURSE, sound=("blood", 4), figure=True))
    return S
