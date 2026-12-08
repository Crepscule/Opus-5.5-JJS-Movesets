# Ryu Ishigori: JJS Skill Builder Moveset

Built with the JJS Skill Builder design prompt (Sections 2 to 7). Source: the Jujutsu Kaisen wiki page for Ryu Ishigori. Canon used: Cursed Energy Discharge (blasts from his cannon-shaped pompadour), Granite Blast (a hyper-concentrated directed beam), explosive cursed energy released on each physical attack, backs-to-backs cursed energy discharge that threw Yuta away, the one-hand block of Rika's beam, and his hunger for a worthy fight ("dessert").

**Cursed energy palette.** Base: amber gold 255, 190, 60, which matches the star on his belt. Core: granite white 255, 250, 235. Awakened: ember 255, 120, 40 with core 255, 235, 200.

All positions, sizes, damage and times are first-pass estimates to tune in the Skill Builder. Animations are described, not given IDs. Sounds are described; search the Roblox audio store for them.

---

## Move 1: Cursed Energy Discharge — a cheap, fast poke that starts the zoning pressure

**Conditions:** None
**Properties:** Defaults

### Branch: Default
1. Animation
   - Description: Ryu tips his head back and the pompadour angles at the target, a quick two-beat draw
   - Looped On/Off: Off
   - Speed: 1
   - Fade In: 0.1
   - Fade Out: 0.1
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 0.4 (covers the windup and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.4
   - Alt Opacity: 1
   - Position: 0, 4.5, 2
   - Alt Position: 0, 4.5, 4.5
   - Size: 1.2
   - Alt Size: 2
   - Time: 0.4
   - Limb: Head
   - Easing Style: Quad
   - Easing Direction: Out
4. Wait
   - Time: 0.2
5. Sound
   - ID: search the Roblox audio store for a short cannon-charge whine (not a loud boom)
   - Speed: 1
   - Volume: 0.5
   - Start: 0
   - End: 0.5
6. Projectile
   - Projectile Tag: discharge1
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 2, 2, 4
   - Speed: 2.2
   - Time: 1.1
   - Stun: 0.6
   - Stun Anim: Off
   - Damage: 4
   - Debree: 0
   - Attack Type: Bullet
   - Blockable: On
   - 360 Block: Off
   - Cancel Enemy: On
   - Clear Knockback: Off
   - Can Kill: On
   - Hit Ragdoll: Off
   - Hit User: Off
   - Single Target: On
   - Aim Last Hit: 0
   - Continue: On (dissipates on the first collision)
   - Filter Interval: 1
   - Branch Target: Discharge Impact
7. Visual
   - Effects: Energy Sparks
   - Projectile Tag: discharge1
   - Amount: 3
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.2
   - Alt Opacity: 1
   - Size: 1.5
   - Alt Size: 1
   - Time: 1.1
   - Easing Style: Linear
8. Wait
   - Time: 0.15
9. State
   - State: Stun (on self)
   - Duration: 0.35
   - Cancel on end: On
   - Disable burst: Off

### Branch: Discharge Impact (on each target hit)
1. Sound
   - ID: a short metallic crack from the impact sounds
   - Volume: 0.5
2. Visual
   - Effects: Sparks
   - Amount: 6
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Size: 1.5
   - Alt Size: 3
   - Time: 0.25
   - Opacity: 0.1
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Relative From Branch: Off
3. Velocity
   - Force: 0, 3, 10
   - Time: 0.25
   - Fade: On
   - Ragdoll: 0.5
   - Relative From Branch: On

**Design notes:** A low-damage, quick-to-start poke that sets distance. It is a Bullet, so Reactive Discharge can counter it. The 0.4 second rooted windup and the 0.5 second stun after it make it unsafe at point blank range, which is the trade for a zoning character.

---

## Move 2: Reactive Discharge — a counter stance that punishes approaches and bullets

**Conditions:** None
**Properties:** Defaults

### Branch: Default
1. Animation
   - Description: arms crossed over the chest, the pompadour angled at the ground, a held guard
   - Looped On/Off: Off
   - Speed: 1
   - Fade In: 0.1
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 1.0 (covers the counter window and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Cylinder
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.6
   - Alt Opacity: 0.9
   - Position: 0, 0, 0
   - Alt Position: 0, 0, 0
   - Size: 2.5
   - Alt Size: 3.5
   - Time: 0.5
   - Limb: HumanoidRootPart
   - Easing Style: Sine
   - Easing Direction: InOut
4. Counter
   - Attack Type: Melee, Bullet
   - Time: 0.5
   - Stun: 1.2
   - Cancel Enemy: On
   - Branch: Reactive Backfire
   - Branch Target: Reactive Stagger
   - Remove On Hit: On
5. Wait
   - Time: 0.5
6. State
   - State: Stun (on self)
   - Duration: 0.5
   - Cancel on end: On

### Branch: Reactive Backfire (on the user, on a successful counter)
1. Sound
   - ID: a deep cannon pop from the blast sounds
   - Volume: 0.8
2. Visual
   - Effects: Shake Medium
   - Time: 0.2
3. Visual
   - Effects: Burst
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Size: 2
   - Alt Size: 6
   - Time: 0.35
   - Opacity: 0.2
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Easing Style: Back
   - Easing Direction: Out
4. Add Awakening
   - Amount: 6%
5. Velocity
   - Force: 0, 2, -18
   - Time: 0.3
   - Fade: On
   - Track: Off
6. Wait
   - Time: 0.1

### Branch: Reactive Stagger (on the countered attacker)
1. Sound
   - ID: a heavy body-impact thud
   - Volume: 0.6
2. Visual
   - Effects: Sparks
   - Amount: 8
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Size: 2
   - Alt Size: 3
   - Time: 0.3
   - Opacity: 0.1
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Relative From Branch: Off
3. Velocity
   - Force: 0, 4, -14
   - Time: 0.3
   - Fade: On
   - Ragdoll: 0.8
   - Relative From Branch: On

**Design notes:** Ryu blocked Rika's beam with one hand, so this stance counters Melee and Bullet only. Explosion, Swarm and Domain attacks cannot be countered, which keeps it honest. A successful counter pushes Ryu back and rewards him with awakening gauge. A counter that never happens still leaves him stunned for 0.5 seconds after the window, and that cost is the trade.

---

## Move 3: Granite Blast (Lesser) — a committed piercing beam that controls a line

**Conditions:** None
**Properties:** Defaults

### Branch: Default
1. Animation
   - Description: the pompadour tilts up, Ryu plants his feet and both fists pull back to the hips, a 0.7 second hold
   - Looped On/Off: Off
   - Speed: 0.9
   - Fade In: 0.15
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 1.4 (covers the charge and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.5
   - Alt Opacity: 1
   - Position: 0, 4.5, 2
   - Alt Position: 0, 4.5, 4
   - Size: 1.5
   - Alt Size: 3
   - Time: 0.7
   - Limb: Head
   - Easing Style: Cubic
   - Easing Direction: In
4. Sound
   - ID: a rising charge whine that climbs in pitch
   - Speed: 1
   - Volume: 0.5
   - Start: 0
   - End: 0.7
5. Wait
   - Time: 0.7
6. Sound
   - ID: a heavy concentrated blast with a crackle tail
   - Speed: 1
   - Volume: 0.7
   - Start: 0
   - End: 1.2
7. Projectile
   - Projectile Tag: granite1
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 3, 3, 16
   - Speed: 3
   - Time: 1.4
   - Stun: 1.2
   - Stun Anim: On
   - Damage: 8
   - Debree: 4
   - Attack Type: Bullet
   - Blockable: On
   - 360 Block: Off
   - Cancel Enemy: On
   - Clear Knockback: Off
   - Can Kill: On
   - Hit Ragdoll: Off
   - Hit User: Off
   - Single Target: Off
   - Continue: Off (pierces every target on the line)
   - Filter Interval: 0.5
   - Branch Target: Granite Hit
8. Visual
   - Effects: Beam
   - Projectile Tag: granite1
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.1
   - Alt Opacity: 1
   - Position: 0, 0, 4
   - Alt Position: 0, 0, 10
   - Size: 3
   - Alt Size: 3
   - Time: 1.4
   - Easing Style: Linear
9. Visual
   - Effects: Shake Medium
   - Time: 0.3
10. Wait
    - Time: 0.4
11. State
    - State: Stun (on self)
    - Duration: 0.7
    - Cancel on end: On

### Branch: Granite Hit (on each target hit)
1. Sound
   - ID: a concussive stone crunch
   - Volume: 0.7
2. Visual
   - Effects: Cleave
   - Amount: 4
   - Color: 255, 190, 60
   - Size: 2
   - Time: 0.3
   - Opacity: 0.2
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Relative From Branch: Off
3. Visual
   - Effects: Shake Medium
   - Time: 0.2
4. Velocity
   - Force: 0, 5, 16
   - Time: 0.3
   - Fade: On
   - Ragdoll: 0.6
   - Relative From Branch: On

**Design notes:** A 1.4 second visible charge (the Velocity lock plus the wait) gives an opponent time to step out of the line. The beam pierces, so it controls a corridor and punishes anyone who stands in it. The 0.7 second stun after the shot is the punishment for a whiff. Up close, Ryu has no follow-up here, so the move loses to a dash-in unless it is first paired with a Bullet counter from Move 2.

---

## Move 4: Pompadour Barrage — a rooted four-shot volley that holds ground

**Conditions:** None
**Properties:** Defaults

### Branch: Default
1. Animation
   - Description: Ryu stands square and pumps one arm down like reloading a cannon, four beats
   - Looped On/Off: On
   - Speed: 1.3
   - Fade In: 0.1
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 1.0 (holds Ryu in place for the whole volley; always set a Time)
   - Fade: Off
   - Track: Off
3. Wait
   - Time: 0.1
4. Projectile
   - Projectile Tag: barrage1
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 1.5, 1.5, 3
   - Speed: 2.0
   - Time: 0.8
   - Stun: 0.3
   - Stun Anim: Off
   - Damage: 2
   - Debree: 0
   - Attack Type: Bullet
   - Blockable: On
   - Cancel Enemy: Off
   - Can Kill: On
   - Hit Ragdoll: Off
   - Hit User: Off
   - Single Target: On
   - Continue: On (dissipates on the first collision)
   - Filter Interval: 1
   - Branch Target: Barrage Hit
5. Visual
   - Effects: Energy Sparks
   - Projectile Tag: barrage1
   - Amount: 2
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.2
   - Alt Opacity: 1
   - Size: 1.2
   - Alt Size: 1
   - Time: 0.8
   - Easing Style: Linear
6. Wait
   - Time: 0.12
7. Loop
   - Loop amount: 3 (repeats the Projectile, Visual and Wait above, back three blocks)
   - Hold: 0.12
8. State
   - State: Stun (on self)
   - Duration: 0.4
   - Cancel on end: On

### Branch: Barrage Hit (on each target hit)
1. Sound
   - ID: a small metallic ping
   - Volume: 0.4
2. Visual
   - Effects: Sparks
   - Amount: 3
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Size: 1
   - Time: 0.2
   - Opacity: 0.1
   - Alt Opacity: 1
   - Relative From Branch: Off
3. Velocity
   - Force: 0, 1, 4
   - Time: 0.2
   - Fade: On
   - Relative From Branch: On

**Design notes:** Four shots of 2 damage each, plus a stagger on every hit. Ryu cannot move for the volley, so a dash-in beats it. It works when the opponent is at range and is trying to walk toward him, because they have to take the volley or stop.

---

## Move 5: Dessert Course (Special, R) — a full-power Granite Blast for a worthy opponent

**Conditions:** Has Target: False (usable only if a valid target is in sight, via the cursor)
**Properties:** No Cancel: On (uninterruptible once started). Everything else default.

### Branch: Default
1. Animation
   - Description: both arms lift, the fists come to the chest, a long slow exhale; the hair cannon fully erect during a 1.2 second hold
   - Looped On/Off: Off
   - Speed: 0.9
   - Fade In: 0.2
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 2.4 (covers the hold and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.4
   - Alt Opacity: 1
   - Position: 0, 4.5, 2
   - Alt Position: 0, 4.5, 3.5
   - Size: 2
   - Alt Size: 4
   - Time: 1.2
   - Limb: Head
   - Easing Style: Cubic
   - Easing Direction: In
4. Visual
   - Effects: Rough Energy
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.6
   - Alt Opacity: 1
   - Position: 0, 0, 0
   - Alt Position: 0, 0, 0
   - Size: 2
   - Alt Size: 1
   - Time: 1.2
   - Limb: HumanoidRootPart
   - Easing Style: Sine
   - Easing Direction: Out
5. Sound
   - ID: a long charge swell
   - Speed: 1
   - Volume: 0.5
   - Start: 0
   - End: 1.2
6. Wait
   - Time: 1.2
7. Visual
   - Effects: Screen Color
   - Color: 255, 190, 60
   - Opacity: 0.4
   - Alt Opacity: 1
   - Time: 0.6
8. Projectile
   - Projectile Tag: dessert1
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 6, 6, 20
   - Speed: 3.5
   - Time: 2.2
   - Stun: 1.6
   - Stun Anim: On
   - Damage: 14
   - Debree: 6
   - Attack Type: Bullet
   - Blockable: On
   - 360 Block: Off
   - Cancel Enemy: On
   - Clear Knockback: Off
   - Can Kill: On
   - Hit Ragdoll: Off
   - Hit User: Off
   - Single Target: Off
   - Continue: Off (pierces)
   - Filter Interval: 0.5
   - Branch Target: Dessert Hit
9. Visual
   - Effects: Beams
   - Projectile Tag: dessert1
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 250, 235
   - Opacity: 0.05
   - Alt Opacity: 1
   - Position: 0, 0, 4
   - Alt Position: 0, 0, 10
   - Size: 6
   - Alt Size: 6
   - Time: 2.2
   - Easing Style: Linear
10. Visual
    - Effects: Shake Heavy
    - Time: 0.4
11. Hitbox
    - Projectile Tag: dessert1
    - Position: 0, 0, 4
    - Size: 4, 4, 4
    - Damage: 0
    - Stun: 0
    - Attack Type: Bullet
    - Single Target: Off
12. Hit Cancel
    - Flip direction: Left (a missed Dessert stuns Ryu)
    - Lag time: 0.8
    - Branch on hit: Dessert Served

### Branch: Dessert Hit (on each target hit)
1. Sound
   - ID: a deep concussive boom with a long tail
   - Volume: 0.8
2. Visual
   - Effects: Cleave
   - Amount: 6
   - Color: 255, 190, 60
   - Size: 3
   - Time: 0.5
   - Opacity: 0.2
   - Alt Opacity: 1
   - Relative From Branch: Off
3. Visual
   - Effects: Shake Heavy
   - Time: 0.4
4. Velocity
   - Force: 0, 8, 22
   - Time: 0.4
   - Fade: On
   - Ragdoll: 1.0
   - Relative From Branch: On

### Branch: Dessert Served (on the user, on a hit)
1. Sound
   - ID: a soft satisfied exhale with a faint chime
   - Volume: 0.5
2. Visual
   - Effects: Screen Color
   - Color: 255, 250, 235
   - Opacity: 0.6
   - Alt Opacity: 1
   - Time: 0.5
3. Add Awakening
   - Amount: 10%

**Design notes:** The payoff is worth the commitment: a 2.4 second rooted charge and a 2.2 second beam, with a stun on a whiff. It can only be used with a target in sight, which fits the character. Reactive Discharge can counter it, since it is a Bullet, so a read on the charge is rewarded.

---

## Move 6: Awakening Activation — "Four Hundred Years of Hunger," a cinematic that is gated by a full bar

**Conditions:** Is Awakened: True (usable only in base state). Has Awk Bar: False, 100% (usable only when Awakening % is at least 100%).
**Properties:** Hide in Awakening: On. No Cancel: On. No Stun: On. Invincible: On (i-frames for the whole sequence).

### Branch: Default
1. Animation
   - Description: Ryu lowers his head, draws the arms wide, and the pompadour rises to full height; a slow two-second sequence
   - Looped On/Off: Off
   - Speed: 0.8
   - Fade In: 0.2
   - Fade Out: 0.3
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 2.0
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Screen Color
   - Color: 255, 190, 60
   - Alt Color: 255, 120, 40
   - Opacity: 0.7
   - Alt Opacity: 1
   - Time: 1.8
4. Sound
   - ID: a low boom with a rising chime
   - Speed: 1
   - Volume: 0.6
   - Start: 0
   - End: 1.0
5. Visual
   - Effects: Shake Medium
   - Time: 0.4
6. Wait
   - Time: 0.4
7. Visual
   - Effects: Cylinder
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 120, 40
   - Opacity: 0.4
   - Alt Opacity: 1
   - Position: 0, 0, 0
   - Alt Position: 0, 12, 0
   - Size: 3
   - Alt Size: 6
   - Time: 1.2
   - Easing Style: Back
   - Easing Direction: Out
8. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 190, 60
   - Alt Color: 255, 235, 200
   - Opacity: 0.2
   - Alt Opacity: 1
   - Position: 0, 0, 0
   - Alt Position: 0, 0, 0
   - Size: 8
   - Alt Size: 14
   - Time: 1.2
   - Limb: HumanoidRootPart
9. Visual
   - Effects: Burst
   - Amount: 1
   - Color: 255, 250, 235
   - Opacity: 0.1
   - Alt Opacity: 1
   - Position: 0, 4.5, 0
   - Alt Position: 0, 4.5, 0
   - Size: 2
   - Alt Size: 5
   - Time: 0.5
   - Limb: Head
10. Sound
    - ID: a bass hit with a cannon blast fired into the sky
    - Speed: 1
    - Volume: 0.8
11. Visual
    - Effects: Shake Heavy
    - Time: 0.6
12. Wait
    - Time: 0.6

**Design notes:** A cinematic that is hard to interrupt and invulnerable for its full length. It is gated by a full bar, so it is a reward, not a neutral tool. The prompt does not define how the Awakening state is entered, so this move assumes the game's own bar switch does that and this move supplies the cinematic only. Confirm this in the Skill Builder.

---

## Move 7: Double Granite — a high and low beam pair that makes the opponent answer both lanes

**Conditions:** Is Awakened: False (usable only in Awakening state)
**Properties:** Hide in Base: On. Hide in Awakening: Off.

### Branch: Default
1. Animation
   - Description: both hands fold to the belt star, and the pompadour splits into two barrels
   - Looped On/Off: Off
   - Speed: 1
   - Fade In: 0.15
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 2.0 (covers the charge and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.4
   - Alt Opacity: 1
   - Position: 0, 4.5, 2
   - Alt Position: 0, 4.5, 4
   - Size: 1.5
   - Alt Size: 3
   - Time: 1.0
   - Limb: Head
   - Easing Style: Cubic
   - Easing Direction: In
4. Sound
   - ID: a dual-tone charge hum
   - Speed: 1
   - Volume: 0.5
   - Start: 0
   - End: 1.0
5. Wait
   - Time: 1.0
6. Projectile
   - Projectile Tag: doubleHigh
   - Position: 0, 6, 4
   - Rotation: 0, 0, 0
   - Size: 3, 3, 14
   - Speed: 3
   - Time: 1.3
   - Stun: 1.0
   - Stun Anim: On
   - Damage: 6
   - Debree: 2
   - Attack Type: Bullet
   - Blockable: On
   - Cancel Enemy: On
   - Can Kill: On
   - Single Target: Off
   - Continue: Off (pierces)
   - Filter Interval: 0.5
   - Branch Target: Double Hit
7. Projectile
   - Projectile Tag: doubleLow
   - Position: 0, 0, 4
   - Rotation: 0, 0, 0
   - Size: 3, 3, 14
   - Speed: 3
   - Time: 1.3
   - Stun: 1.0
   - Stun Anim: On
   - Damage: 6
   - Debree: 2
   - Attack Type: Bullet
   - Blockable: On
   - Cancel Enemy: On
   - Can Kill: On
   - Single Target: Off
   - Continue: Off (pierces)
   - Filter Interval: 0.5
   - Branch Target: Double Hit
8. Visual
   - Effects: Beams
   - Projectile Tag: doubleHigh
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.05
   - Alt Opacity: 1
   - Size: 3
   - Alt Size: 3
   - Alt Position: 0, 0, 10
   - Time: 1.3
9. Visual
   - Effects: Beams
   - Projectile Tag: doubleLow
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.05
   - Alt Opacity: 1
   - Size: 3
   - Alt Size: 3
   - Alt Position: 0, 0, 10
   - Time: 1.3
10. Visual
    - Effects: Shake Medium
    - Time: 0.3
11. Wait
    - Time: 0.6
12. State
    - State: Stun (on self)
    - Duration: 0.6
    - Cancel on end: On

### Branch: Double Hit (on each target hit)
1. Sound
   - ID: a sharp crack
   - Volume: 0.7
2. Visual
   - Effects: Sparks
   - Amount: 5
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Size: 2
   - Alt Size: 3
   - Time: 0.25
   - Relative From Branch: Off
3. Velocity
   - Force: 0, 4, 10
   - Time: 0.3
   - Fade: On
   - Ragdoll: 0.5
   - Relative From Branch: On

**Design notes:** The two beams come from the same moment, one at head height and one at the waist. An opponent who blocks one lane has to be somewhere else for the other, so this is a high and low check. It is still a stationary move with a 0.6 second stun after, so it stays readable.

---

## Move 8: Backfire Retreat — an escape that uses the cursed energy discharge behind him

**Conditions:** Is Awakened: False (usable only in Awakening state)
**Properties:** Hide in Base: On. Hide in Awakening: Off.

### Branch: Default
1. Animation
   - Description: Ryu braces, the pompadour fires backward and his body is pushed back by the recoil
   - Looped On/Off: Off
   - Speed: 1.2
   - Fade In: 0.05
   - Fade Out: 0.2
   - Last Hit: -1
2. Sound
   - ID: a cannon recoil whoomp with a crackle
   - Speed: 1
   - Volume: 0.7
   - Start: 0
   - End: 0.6
3. State
   - State: i-frames (on self)
   - Duration: 0.35
   - Cancel on end: Off
   - Disable burst: Off
4. Velocity
   - Force: 0, 2, -35
   - Time: 0.35
   - Fade: On
   - Track: Off
5. Visual
   - Effects: Burst
   - Amount: 6
   - Color: 255, 190, 60
   - Alt Color: 255, 120, 40
   - Size: 2
   - Alt Size: 4
   - Position: 0, 2, -2
   - Alt Position: 0, 2, -2
   - Time: 0.4
   - Opacity: 0.2
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Easing Style: Quad
   - Easing Direction: Out
6. Visual
   - Effects: AfterImage2
   - Color: 255, 190, 60
   - Alt Color: 255, 120, 40
   - Opacity: 0.3
   - Alt Opacity: 1
   - Time: 0.5
7. Hitbox
   - Position: 0, 2, -3
   - Size: 6, 6, 4
   - Damage: 5
   - Stun: 0.8
   - Stun Anim: On
   - Attack Type: Explosion
   - Blockable: On
   - 360 Block: On
   - Cancel Enemy: On
   - Single Target: Off
   - Branch Target: Recoil Knock
8. Wait
   - Time: 0.45
9. State
   - State: Stun (on self)
   - Duration: 0.25
   - Cancel on end: On

### Branch: Recoil Knock (on each target hit)
1. Sound
   - ID: a heavy impact thump
   - Volume: 0.6
2. Velocity
   - Force: 0, 4, 14
   - Time: 0.35
   - Fade: On
   - Ragdoll: 0.6
   - Relative From Branch: On

**Design notes:** Canon: Ryu discharged cursed energy when his back collided with Yuta and sent him flying. This move is that idea as an escape. The i-frames cover the retreat, the back blast punishes a pursuer, and the Explosion attack type means it cannot be countered. The 0.25 second landing stun is short, so it is the right answer after a bad position, not a free reset.

---

## Move 9: Crater Field — a ground telegraph that leaves a damaging zone

**Conditions:** Is Awakened: False (usable only in Awakening state)
**Properties:** Hide in Base: On. Hide in Awakening: Off.

### Branch: Default
1. Animation
   - Description: a fist slams into the ground and the pompadour fires down into it
   - Looped On/Off: Off
   - Speed: 1
   - Fade In: 0.1
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 1.2 (covers the telegraph and the wait below)
   - Fade: Off
   - Track: Off
3. Visual
   - Effects: Ring
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 190, 60
   - Opacity: 0.6
   - Alt Opacity: 0.1
   - Position: 0, 0.2, 8
   - Alt Position: 0, 0.2, 8
   - Size: 10
   - Alt Size: 4
   - Time: 0.6
   - Limb: HumanoidRootPart
   - Easing Style: Linear
4. Wait
   - Time: 0.6
5. Sound
   - ID: a deep ground crack with an explosion
   - Speed: 1
   - Volume: 0.8
6. Visual
   - Effects: Rough Energy
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.2
   - Alt Opacity: 1
   - Position: 0, 0, 8
   - Alt Position: 0, 0, 8
   - Size: 8
   - Alt Size: 9
   - Time: 1.6
   - Limb: HumanoidRootPart
   - Easing Style: Sine
   - Easing Direction: Out
7. Hitbox
   - Position: 0, 0, 8
   - Size: 16, 4, 16
   - Damage: 3
   - Stun: 0.8
   - Stun Anim: On
   - Attack Type: Explosion
   - Blockable: On
   - Cancel Enemy: On
   - Single Target: Off
   - Branch Target: Crater Burn
8. Visual
   - Effects: Shake Heavy
   - Time: 0.4
9. Wait
   - Time: 0.5
10. State
    - State: Stun (on self)
    - Duration: 0.5
    - Cancel on end: On

### Branch: Crater Burn (on each target hit, damage over time)
1. Velocity
   - Force: 0, 1, 0
   - Time: 0.2
   - Fade: On
   - Relative From Branch: On
2. Add Health
   - Amount: -2
3. Visual
   - Effects: Sparks
   - Amount: 3
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Size: 1.5
   - Alt Size: 2
   - Time: 0.25
   - Opacity: 0.1
   - Alt Opacity: 1
   - Limb: HumanoidRootPart
   - Relative From Branch: Off
4. Loop
   - Loop amount: 3 (repeats the Add Health and Visual above, back two blocks)
   - Hold: 0.5

**Design notes:** The 0.6 second ring is a readable telegraph, so the answer is to leave the area. A player who stays takes 3 damage on the hit and then 2 damage on each tick, which cannot kill. The zone stays a threat for the whole duration, which is zoning, and the windup and stun are the cost.

---

## Move 10: Second Helping — a beam that becomes a double beam when pressed again within 2 seconds

**Conditions:** Is Awakened: False (usable only in Awakening state)
**Properties:** Hide in Base: On. Hide in Awakening: Off.

### Branch: Default
1. Tag
   - Tag: UseTwice
   - Value: 10
   - Check: On
   - Branch: UseTwice
   - Time: 2.0
   - Last Hit: -1
2. Tag
   - Tag: UseTwice
   - Value: 10
   - Add/Remove: On
   - Set: On
   - Time: 2.0
3. Animation
   - Description: a short two-beat charge
   - Looped On/Off: Off
   - Speed: 1.2
   - Fade In: 0.1
   - Fade Out: 0.2
   - Last Hit: -1
4. Velocity
   - Force: 0, 0, 0
   - Time: 0.6 (covers the charge and the wait below)
   - Fade: Off
   - Track: Off
5. Visual
   - Effects: Circle Glow
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.5
   - Alt Opacity: 1
   - Position: 0, 4.5, 2
   - Alt Position: 0, 4.5, 4
   - Size: 1.2
   - Alt Size: 2.5
   - Time: 0.3
   - Limb: Head
6. Wait
   - Time: 0.3
7. Sound
   - ID: a heavy blast from the blast sounds
   - Speed: 1
   - Volume: 0.7
8. Projectile
   - Projectile Tag: second1
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 2, 2, 12
   - Speed: 3
   - Time: 1.2
   - Stun: 0.8
   - Stun Anim: On
   - Damage: 5
   - Debree: 2
   - Attack Type: Bullet
   - Blockable: On
   - Cancel Enemy: On
   - Single Target: Off
   - Continue: Off (pierces)
   - Filter Interval: 0.5
   - Branch Target: Second Hit
9. Visual
   - Effects: Beams
   - Projectile Tag: second1
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.05
   - Alt Opacity: 1
   - Size: 2
   - Alt Size: 2
   - Alt Position: 0, 0, 10
   - Time: 1.2
10. Wait
    - Time: 0.3
11. State
    - State: Stun (on self)
    - Duration: 0.35
    - Cancel on end: On

### Branch: UseTwice (the second press, within 2 seconds)
1. Animation
   - Description: both hands drive forward, the pompadour recoils and fires at double width
   - Looped On/Off: Off
   - Speed: 1.1
   - Fade In: 0.05
   - Fade Out: 0.2
   - Last Hit: -1
2. Velocity
   - Force: 0, 0, 0
   - Time: 0.4
   - Fade: Off
   - Track: Off
3. Sound
   - ID: a heavier second cannon blast
   - Speed: 1
   - Volume: 0.8
4. Projectile
   - Projectile Tag: second2
   - Position: 0, 4, 4
   - Rotation: 0, 0, 0
   - Size: 4, 4, 18
   - Speed: 3.5
   - Time: 1.5
   - Stun: 1.2
   - Stun Anim: On
   - Damage: 9
   - Debree: 4
   - Attack Type: Bullet
   - Blockable: On
   - Cancel Enemy: On
   - Single Target: Off
   - Continue: Off (pierces)
   - Filter Interval: 0.5
   - Branch Target: Second Hit
5. Visual
   - Effects: Beams
   - Projectile Tag: second2
   - Amount: 1
   - Color: 255, 120, 40
   - Alt Color: 255, 235, 200
   - Opacity: 0.05
   - Alt Opacity: 1
   - Size: 4
   - Alt Size: 4
   - Alt Position: 0, 0, 10
   - Time: 1.5
6. Visual
   - Effects: Shake Heavy
   - Time: 0.4
7. Wait
   - Time: 0.4
8. State
   - State: Stun (on self)
   - Duration: 0.6
   - Cancel on end: On

### Branch: Second Hit (on each target hit)
1. Sound
   - ID: a heavy concussive hit
   - Volume: 0.7
2. Velocity
   - Force: 0, 6, 18
   - Time: 0.3
   - Fade: On
   - Ragdoll: 0.8
   - Relative From Branch: On

**Design notes:** The first press is a fast, smaller beam. A second press within two seconds turns it into a wider beam, so a confirmed read on the first beam is rewarded. Both beams are rooted, so this is a commitment move, not a chase tool.

---

## Moveset Overview

Ryu's kit is about range and control. His base set (Cursed Energy Discharge, Reactive Discharge, Granite Blast (Lesser), Pompadour Barrage) gives him a cheap poke, a counter for Melee and Bullet attacks, a committed piercing beam and a rooted volley, and every one of them is slow enough to read. Dessert Course is his full-power answer, a long charge for a target he can see. Awakening is gated by a full bar: the Activation is a cinematic that cannot be interrupted, and the four awakened moves are a high and low beam pair, a back-blast escape, a ground zone that ticks damage, and a beam that becomes a double beam on a second press.

Strengths: he controls lanes and corridors, his counter stance covers the approaches that a zoning character has to answer, and the awakened kit adds an escape and a zone. Weaknesses: every move is rooted or committed, his only up-close answers are the counter and the back blast, and a dash-in punishes most of his base moves. The gameplan is to keep the opponent at range and make every approach cost them, with the counter and the Bullet interactions covering the moments when they do come in.
