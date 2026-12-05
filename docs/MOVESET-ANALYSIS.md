# Moveset analysis

Three existing movesets were read in full before this repo's kits were rebuilt: Yu in
*Persona 4 Arena Ultimax*, Joker in *Super Smash Bros. Ultimate*, and Makoto in *Persona 3
Reload* (his Personas and Theurgy). All three are fighting-game movesets, so their parts
map onto JJS's slots rather than onto an RPG's command list. Sources are in
[RESEARCH.md](RESEARCH.md).

## What each source moveset is made of

### Yu (P4AU, [Dustloop](https://www.dustloop.com/w/P4AU/Yu_Narukami))

| Source move | Input | Kind | In this moveset |
|---|---|---|---|
| 5A-5AA-5AAA | A,A,A | jab, kick, then a jumping slash that launches | M1 string, hit 4 launches |
| 5B / 2B | B / 2B | horizontal slash; two-hit anti-air | M1 reach and angles |
| Zio | 236C/D | Izanagi's full-screen bolt; D is short range but dash-cancellable | 1: projectile plus shock on impact |
| Swift Strike | 214C/D | low slide *with* Izanagi; low-profiles; D travels further | 2: low slide, a hit leads into a second pass |
| Raging Lion | 214A/B | diving sword thrust, **overhead**, 7 versions including a feint | 3: leap into diving overhead, drives the target down |
| Heroic Bravery | 236A/B | A: electric vertical slash; B: **command grab** | 4: unblockable grab |
| Lightning Flash | 236236A/B | dashing thrust super with huge corner carry | R: super |
| Ziodyne | 236236C/D | 34-hit full-screen lightning, invincible startup | Awakened 1 |
| Cross Slash | 214214C/D | awakened: electrified slash, Izanagi slams a spear | Awakening animation |
| Myriad Truths | 222C+D | instant kill: katana into the floor, Izanagi's column of light | Awakened 4 |
| Big Gamble | B+D | invincible reversal uppercut | not used (the R slot holds the super) |

### Joker (SSBU, [SmashWiki](https://www.ssbwiki.com/Joker_(SSBU)))

| Source move | Input | Kind | In this moveset |
|---|---|---|---|
| knife, 3 hits | jab | inward slash, backhand stab, outward slash | M1 string |
| hook kick | forward air | kick that closes the knife string | M1 hit 4 |
| dash attack | dash | roundhouse kick into a spinning side kick | Dash |
| Gun / Gun Special | neutral special | fast shots; hold to fire more; Arsene fires three at once | 1 |
| Eiha / Eigaon | side special | curse projectile that keeps damaging; Eigaon is faster and bursts | 2 / awakened 2 |
| Grappling Hook | up special | tether that also catches opponents and starts combos | 3 |
| Wings of Rebellion | up special (Arsene) | no hitbox, long invincibility, high rise | awakened 3 |
| Rebel's Guard | down special | stance that feeds the Rebellion Gauge, weak counter-swipe | 4 |
| Tetrakarn / Makarakarn | down special (Arsene) | melee counter and projectile reflector | awakened 4 |
| All-Out Attack | Final Smash | "Ravage them!", rush and cinematic finisher | R |

The Rebellion Gauge — filled by taking damage, spent to summon Arsene — is the awakened
state itself: every special in keys 2-4 is replaced by its Arsene version, which is exactly
what happens in Smash. That is why this is the most source-faithful of the three.

### Makoto (P3R, [Theurgy](https://megamitensei.fandom.com/wiki/Theurgy), [Orpheus](https://megamitensei.fandom.com/wiki/Orpheus))

| Source | Kind | In this moveset |
|---|---|---|
| Evoker | gun-like device held to the temple; every summon starts with it | animation opening every Persona skill |
| Orpheus | Lv 1 Fool Persona, fire ("Master of Strings") | 1: Agi |
| Thanatos | Death Persona that bursts out of Orpheus' head | R: scythe reap |
| Mamudo | the Dark/curse line (P3 skill) | 2: curse wave, long stun, no launch |
| Shift | P3R's turn pass | 3: awakening gauge, heal, speed |
| Cadenza | fusion spell, Orpheus + Apsaras: heal, accuracy/evasion up | 4: heal and speed/jump |
| Armageddon | Theurgy, Helel + Satan: ultimate Almighty to all foes | Awakened 3 |
| Messiah | Orpheus + Thanatos fused | awakening |
| Theurgy gauge | fills from melee and Persona skills; cannot miss | awakening burden and hit-confirm gain |

P3R's Theurgy replaced the older Fusion Spells, and Makoto, as a Wild Card, performs them
by pairing Personas. So his "install" is the gauge, and his big moves are pairings.

## What the good movesets share

Read side by side, the three have the same skeleton, and each part exists to answer a
different situation:

1. **A low and an overhead** (Swift Strike / Raging Lion, Joker's down tilt and hook kick).
   Without both, an opponent can simply hold one guard direction.
2. **A grab that beats blocking** (Heroic Bravery B, Joker's grab game). It is what makes
   a blocking opponent do something else.
3. **A projectile, and a reason to fear it** (Zio, Gun, Eiha). Reach is how a melee
   character gets to start.
4. **A counter or a reversal** (Cross Slash's crumple, Rebel's Guard, Big Gamble). It
   punishes an opponent who commits.
5. **A movement option with invincibility** (Yu's dash, Grappling Hook).
6. **One clear super, then an install** (Lightning Flash; Izanagi-no-Okami, Arsene).
7. **A hit-confirm route on every attack**: each move states what happens *if* it lands,
   not just what it looks like.
8. **Different sound and light for different moves**, so a fight reads without looking at
   a move list.
9. **Long cooldowns on the strong options and short ones on the basics**, so the strong
   option is a decision rather than a habit.
10. **Telegraphs on the big moves** (Cross Slash's invincible startup, Ziodyne's 5+14f),
    which is how the opponent gets a fair chance to react.

## What the earlier version of this repo got wrong

The first three revisions failed exactly where the sources are strong:

- **Every skill was the same kind of move**: a forward hitbox with a projectile. No low,
  no overhead, no grab, no counter. Any opponent could hold one guard and wait.
- **Nothing punished blocking**, so there was no reason to block, and no reason not to.
- **The Personas were decoration**: a column of light played, then a generic hit landed.
  In the sources the Persona *is* the attack (Izanagi's spear, Thanatos' scythe).
- **One sound per move**, repeated on every hit, and effects that fired at the caster
  instead of at the point of contact.
- **A random critical hit** (the Black Flash branch) stood in for a kit: damage came from
  a dice roll, not from a move. It is removed from every generator, and `EFFECTS` no
  longer contains the effect, so a build that uses it fails.
- **Cooldowns were guessed per move** with no relationship between them.

## What was rebuilt

| Character | Kits now in the repo |
|---|---|
| Yu | Zio, Swift Strike, Raging Lion, Heroic Bravery (grab), Lightning Flash; awakened Ziodyne and Myriad Truths |
| Makoto | Agi, Mamudo, Shift and Cadenza; Thanatos on R; awakened Armageddon |
| Ren | Gun, Eiha, Grappling Hook, Rebel's Guard, All-Out Attack; awakened Eigaon, Wings of Rebellion, Tetrakarn/Makarakarn |

Every skill opens with the right summon (a card for Yu and Ren, the Evoker for Makoto),
every confirmed hit has its own sound and light, and each big move is telegraphed.
