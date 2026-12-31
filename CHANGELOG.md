# Hero of the Empire: New Dawn 0.61b

[![Download map](https://img.shields.io/badge/DOWNLOAD%20MAP-238636?style=for-the-badge)](https://github.com/ConRelly/hote-new-dawn/blob/main/README.md#downloads)

## TL;DR

- **Multiplayer stability:** hardened match initialization, shared HUD and Swap handling, inventory/Belt cooldowns, boss effects and cleanup. Reduced several potential sources of desync; multiplayer reports are still welcome.
- **Farming passives:** eligible kills by your units can now grant permanent progression, with an 80% admission chance for ordinary lane creeps and eligible respawning enemies, including repeatable bosses.
- **Chronos:** strengthened cooldown protection against resets, duplicate copies, transfers and identical summons. Hunter can accumulate stacks on eligible companions.
- **Worker:** borrowed Town Hall Facility research now applies to the correct hero. Eligible non-percentage research caps are 50 in Abyss. Turbo mines now generate **50% more gold and XP**, instead of 100%.
- **Bosses and items:** Sword Master allows late entrants, Final Boss area damage can hit hostile nonhero combat units, Spirit Crystal's burst hits all eligible nearby enemies, and numerous legacy gameplay and cleanup issues have been corrected.
- **Interface:** redesigned the Swap panel to match the Custom HUD, fixed click-through, improved tooltips and portraits, and corrected some displayed damage values.

## Multiplayer stability and performance

- Separated presentation-only HUD state from shared gameplay decisions more carefully. Compact skill routing now uses deterministic ability and order information rather than client-dependent tooltip text. Hardened shared frame/trigger initialization, readiness checks, fallback setup controls and UI parent validation.
- Corrected inventory tooltip refreshes for affected dynamic items when they are dropped and returned to the same slot. Changes preserve ordinary item, Belt and Growth behavior.
- Terrain-warning effect selection uses shared terrain information rather than client-dependent height queries to choose between effect types. Visual height remains presentation-only.
- Restricted the generic on-hit boss aggro assist to level 201+ bosses, allowing older bosses to follow their own encounter rules. Corrected temporary-location ownership in Glacial Wolf retaliation and other delayed effects.
- Reduced redundant spell dispatch, repeated damage queries and unnecessary temporary location/group/player-force allocations. Corrected ownership and cleanup for delayed spells, summons, quests, lane waves and boss effects, including overlapping casts.

These are targeted stability and correctness changes, not a claim that every multiplayer desync has been eliminated. Please include the client version, map, replay, and affected players' error/desync logs if a dropout occurs, especially during loading or item swaps.

## Farming, progression and balance

**Permanent farming passives.** Assassin Mastery, Dragon Clan tasks, Flesh Absorption, Glacial Toughness, Unholy, Archer's Bow and Bloodthirsty now support the appropriate owned-unit kill routes, including borrowed versions. The extra admission roll is 80% for eligible respawning camps, repeatable bosses and ordinary lane creeps. Existing skill-specific chances, thresholds, caps and direct hero credit are preserved. Temporary effects and Bloodthirsty's combat healing are not granted simply by the new permanent-stack route. Illusions, dummies, structures and ineligible targets do not qualify.

**Hunter / The World Is My Prey.** Eligible owned summons and companions can carry the item and collect stacks. At most one eligible physical copy on the allied team gains a stack from a qualifying kill, using the existing winner-selection priorities. Independent items do not each receive a stack.

**Chronos.** The 240-second and upgraded 180-second cooldowns are protected even when the item changes hands, is placed in the Belt, or another ability attempts a cooldown reset. Identical nonhero unit types controlled by the same player share the Chronos restriction; different players, other unit types and independent heroes remain separate. Tireless Resistance is not intended to reset item cooldowns.

**Worker and borrowed Town Hall.** Corrected recipient binding for Facility hero research, including borrowed Town Hall. The nine eligible flat/non-percentage research lines can reach rank 50 in Abyss. Percentage-based Muscular Training retains its existing cap. Classic-mode caps and ordinary research pacing remain unchanged. Fixed a Titan max-health recalculation during an active Maim effect.

**Mine economy.** Native and borrowed mines grant 1.5× gold and XP in Turbo, rather than 2×. Solo and Team XP modes both follow this rule; personal XP modifiers and the Team mode's one-third share remain. Classic mine rates and other Turbo rewards are unchanged. Fractional gold is carried between payouts.

**Harborym.** Reduced later guaranteed gem rewards from 12 to 9 fragment equivalents at level 50, and from 15 to 12 at level 60. The total is now 33 instead of 39. Earlier milestones and the separate Abyss Growth rolls are unchanged.

## Encounter and item fixes

- Other players can join an already-active Sword Master challenge when they reach the fight. The challenge duration, single attempt and team settlement rules are unchanged.
- Alpha Predator, Aiolos, Moran, Sword Master and Cosmos now include eligible hostile nonhero combat units and illusions in selected damaging area effects. Hero-specific targets and controls remain hero-specific; these are not blanket changes to all boss abilities.
- Spirit Crystal splits shared damage as Pure damage. On linked death the surviving unit receives the 2.4× burst, and on expiry the 1.5× accumulated Pure damage now reaches all eligible enemies within 600 range. The 20-second link and 90-second cooldown remain.
- Fixed alternative-recipe ingredient conservation for Dragonbane, Excalibur and Inmortal. Five hidden recipes now accept exactly their displayed gold cost; corrected Black Deity's displayed price to 150,000.
- Fixed the Neptune Trident drop location and several delayed spell and item effects that could use a different cast's position or actor. Growth Pulsar's effect now resumes after hero revival.
- Fixed Thief Speed Absorption over-subtracting Agility if the ability is leveled while its temporary bonus is active. Corrected Firelord Pyroclasm rank 4 missing its documented +500 damage per hit and a misleading Pillar of Flame label.
- Corrected Rune/item and quest cleanup, temporary reward positions, overlapping Pyromancer reward/wall effects and Brood Mother group ownership. Rite preserves leftover odd-charge Stone/Granite Tokens instead of consuming an unused charge.
- Damage popups in affected paths now reflect admitted damage/HP removed rather than an earlier unmitigated or overkill value.

## Interface

- Swap now uses the same dark blue/gold Warcraft-inspired visual treatment as the other Custom HUD panels. Aligned controls and hero grid, fixed Close clicks activating underlying HUD controls, and improved hover details. Custom and Classic HUD switching remains supported.
- Corrected affected Classic/HD portrait model or icon references and repeated HUD registration paths.
- Updated tooltips for farming passives, Facility research, Spirit Crystal, hidden recipes, and other corrected mechanics. Some unusual item and ability combinations have narrower validation to avoid selecting the wrong item or casting the wrong skill.
- The general-purpose item autocast UI is **not** included in this stability release.

## Validation and known issues

Both Normal and Lab were compiled against portable and Warcraft III 1.36 API libraries, verified against their intended archive members, and each passed 1,043 modeled progression checks. The exact Normal candidate was smoke-tested by the maintainer. Additional isolated native tests covered selected Chronos, boss damage, Hunter and startup paths on 1.36.1. This is not a measurement of FPS, a full match test of every mechanic, or proof of stability on all multiplayer clients.

The previously documented workaround for two simultaneously equipped Growth Celestial Swords still applies: if enchanting one leaves the weaker aura active, unequip and re-equip the enchanted copy. Save/load HUD restoration across separate client sessions is still under investigation.

**Downloads:** [New Dawn 0.61b Normal](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.61b/HOTE.New.Dawn.0.61b.w3x) for regular Reforged matches, [0.61b Lab](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.61b/HOTE.New.Dawn.0.61b.Lab.w3x) for testing. All players should use the same file. Legacy 0.58b is unchanged.

[Report a bug](https://github.com/ConRelly/hote-new-dawn/issues/new/choose) · [Testing guide](https://github.com/ConRelly/hote-new-dawn/blob/main/docs/TESTING.md)

---

# Hero of the Empire: New Dawn 0.61

[![Download map](https://img.shields.io/badge/DOWNLOAD%20MAP-238636?style=for-the-badge)](https://github.com/ConRelly/hote-new-dawn/blob/main/README.md#downloads)
[![Support on Patreon](https://img.shields.io/badge/Support%20on%20Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white)](https://www.patreon.com/cw/conrelly)

## TL;DR

- **Two new Growth items:** Celestial Sword and Eloquence of Hermes (77 total). Ten eligible recipes now have a **20%** chance to produce Growth items in Abyss.
- **Harborym:** guaranteed gem rewards every 10 levels through level 60. **Santa:** removed coal, increased permanent stat and HP rewards in Abyss. **Rite:** depositing loot in the buyback shops now awards gold.
- **Custom HUD rework:** bottom hero panel, customizable item hotkeys, enemy inventory inspection and **Ctrl + NumPad** swaps between Equipped and Belt.
- **Blacksmith (BS):** Forge ultimate cooldown reduced to 100 / 95 / 90 / 85 seconds (from 200), allowing more crafting and gold generation. Poison Spear crafting permanently grants +5 to each attribute (+10 in Turbo), five times the previous bonus.
- **Performance:** optimized several Final Boss skills, the incoming damage and combat systems, item procs, and Heavy Weapons Specialist (especially Armor Shred with rapid attacks and Muramasa).

For **Warcraft III: Reforged**, with HD or Classic graphics. [Choose your map and see how to install it](https://github.com/ConRelly/hote-new-dawn/blob/main/README.md#downloads). Pick **Normal** for regular games or **Lab** for testing. Everyone in the lobby needs the same file. Legacy 0.58b stays separate.

## Growth items and balance

**Celestial Sword** and **Eloquence of Hermes** now have Growth versions. Both can come from Blacksmith merges or eligible boss drops. You can still get the originals.

<details>
<summary>Show the two new items, recipes and damage examples</summary>

**G** means the item’s Growth Level after enchanting. The examples below use the in-game formulas.

- ![Green](docs/changelog/colors/20c000.svg) **Celestial Sword (Growth)** — Divine Sword + Royal Emblem + Rune Sword, with a **20%** Growth roll in Abyss. Also eligible from the **125+ effective boss level** one-time Growth loot pool (including Harborym's level 60 roll). Gives **16,800 HP + 350/G**, **160% attack speed** and a personal **+250% attack damage** aura that gains **0.2 percentage points/G**. At G200 that's **86,800 HP and +290% damage**.
- ![Blue](docs/changelog/colors/0042ff.svg) **Eloquence of Hermes (Growth)** — Hermes + Sacred Sword, with a **20%** Growth roll in Abyss. Also eligible from the **100+ effective boss level** one-time Growth loot pool (including Harborym's level 59 and 60 rolls). Gives **1,500 AGI + 14/G** and **400 armor + 4/G**. On enemy attack start, deals Spell damage equal to **(3 + 0.025 × G) × total AGI**. At G200 that's **8× AGI**. Only the strongest copy supplies the multiplier.

</details>

**Growth recipe chances.** Ten eligible recipes now have a **20%** Growth chance in Abyss, including the Doombringer scroll recipe and the two new Growth items. This doubles the previous 10% chance for the eight existing recipes. Other eligible Blacksmith merges remain at 10%.

<details>
<summary>Recipes with a 20% Growth chance</summary>

Aegle, Ares, Celestial Sword, Doombringer, Elite Hell Grimoire, Eloquence of Hermes, Figurine of Ultimatum, God's Guard Shell, Mana Crystal and True Raven Sword.

</details>

**Mana Crystal (Growth)** now gives **11 INT/G**, up from 9. **Riddle of Onyx (Growth)** now correctly applies its scaling damage aura. Previously it always applied the Classic +70% damage bonus instead of the Growth bonus shown in the tooltip. The Growth rate is reduced from 0.5 to 0.3 percentage points/G, giving **+70% damage plus 0.3 percentage points/G**, or **+130% at G200**.

## Crafting and rewards

**Blacksmith (BS).** Forge ultimate cooldown reduced from **200 seconds at every rank** to **100 / 95 / 90 / 85 seconds**, allowing more equipment merges and gold generation. Crafting Poison Spears with Throwing Weapons (`-TWP`) permanently grants **+5 STR, AGI and INT** per craft, or **+10 each in Turbo**. Borrowed Throwing Weapons gets the same bonus.

**Harborym.** Guaranteed gem rewards at the following level milestones, once per milestone per match. If a milestone is skipped, unclaimed rewards are granted on the next kill.

| Harborym level | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---:|---:|---:|---:|---:|---:|
| Reward | Gem Fragment | Gem Fragment 2 | Gem Fragment 3 | Sapphire Refined Fragments | Sapphire | Perfect Sapphire |

Total guaranteed rewards: **39 Gem Fragment equivalents**. In Abyss, levels **58, 59 and 60** also give separate Growth loot rolls of **11%, 23% and 38%**, using effective boss levels 90, 115 and 145 respectively. Each roll is used only once per match, whether it succeeds or fails.

**Santa.** Coal has been removed from the present pool and the Silversmith exchange. Presents can award Gem Fragments or Zeral Amulet; the former coal outcome now awards **750 gold** (**1,500 in Turbo**). In Abyss, permanent attribute and max HP rewards are multiplied by **5**. Each permanent HP reward is **500–4,000 HP** in Abyss (100–800 outside Abyss).

**Rite cleanup.** After 20 seconds, the player who started cleanup receives **50% of the buyback price** for deposited loot. Common gear pays **100 gold** per item (200 to reclaim); legendary gear pays **200–500 gold** (400–1,000 to reclaim). Use `-rite` for common loot, `-ritel` for legendary loot or `-riteall` for both. `-rite` and `-riteall` also sell eligible healing/mana consumables and Santa gear directly, and collect coins. Eligible Santa gear sells for **1,050–4,500 gold**; Water Orb and Divine Amulet go to buyback instead. Growth items and Zeral Amulet are excluded from cleanup. Stone and Granite Tokens are deposited in two-charge units; keep odd-charge stacks if you need the remainder.

## Custom HUD and item hotkeys

**Custom HUD (Dock):** a redesigned bottom panel for hero portrait, HP, mana, combat stats, skills and inventory. The minimap defaults to the lower left. Enable with `-hud on` or return to Classic with `-hud off`. **Hide** and **Show** control the top buttons.

- Hover your level for XP to the next level and its Growth multiplier. Hover your stats for attack, defenses and regeneration. Use `-hudstyle split` to see base attributes and bonuses separately.
- Selecting visible enemy units now displays their mana and equipment, including enemy heroes such as Doom. Item tooltips are available on hover.
- Open **Hotkeys** to configure optional item shortcuts. Six presets: Native only, Ctrl Row, 1–6, Hybrid, Ctrl Grid and Right Grid. Click a slot and press the desired key or combination; **Apply** saves, **Esc** cancels capture and **Backspace** clears the optional key. Native NumPad shortcuts remain active.

| With your hero selected | What happens |
|---|---|
| NumPad 7/8, 4/5, 1/2 | Use the matching slot in the visible tray (Equipped or Belt). |
| Ctrl + the same NumPad key | Swap that slot between Equipped and Belt from either tray. |
| Optional item hotkey | Use the matching Equipped or Belt slot. |
| Shift + optional item hotkey | Swap the matching slot; Ctrl + Shift is used for shortcuts that already include Shift or Ctrl. |
| A letter already used by an active hero skill | The mapped skill takes priority over the item shortcut, even with Shift. |

## Boss fights

**Aiolos (Shard Spiral).** The two-hit limit is now per target, per wave instead of per target, per cast. Each of the seven waves can deal up to two shard hits to the same target. Damage per hit is unchanged; shards blocked by the hit limit no longer display a false impact effect.

**Aiolos and Cosmos.** Fixed flying charge movement over ground-blocking obstacles when the route is flyable. Aiolos has new blue lightning takeoff visuals. Cosmos has **250,000 maximum and starting mana**, no natural mana regeneration, and refills mana on each life transition. Mana lost during a life is not automatically restored.

## Interface fixes

- The Classic HUD uses shorter numbers for large stats and restores its minimap and stat rows when you switch back from Custom. Compact shows Heavy Weapons Specialist's **Unstable Projectile, Armor Shred and Overdrive** passives.
- Adjusted Move Here, To Saved and Swap button positions. Improved the readability of Holy gain displays, Belt and skill tooltips, and the Enchant window background.

## Performance optimizations

- **Final Boss skills:** reduced repeated target validation, position and collision checks, terrain probes and effect updates. This covers Aiolos' Shard Spiral, Gravity and Push; Moran's Overvoid; Sword Master's Omnislash, Cold Fall, Electric Whirlwind and Jump Crit; and Cosmos' Galactic Stars, Dragon's Rage and Comet Kick. Selected visual updates for Space Mist, Cold Fall and Moran's falling meteor use a lower update rate outside critical warning and impact windows. Skill damage and hit timing were preserved by the performance changes.
- **Damage and combat systems:** reduced unnecessary damage-event processing when the relevant boss or effect is not active, including ordinary hits against non-Final Bosses. Optimized the damage caps and repeated-halving calculations for Aiolos and Moran, Cosmos' phase admission and ward checks, Sword Master's health reserve checks and Alpha Predator's damage routing. Also reduced redundant aggro, remote retaliation and armor-floor checks. Existing damage formulas, guard chances, timings and phase rules are unchanged.
- **Items and procs:** reduced repeated inventory, charge and ability-level reads used by Hunter and The World Is My Prey, Golden Sword, Decapitator III/IV and Ares. Doombringer's scripted proc target checks were also streamlined. Hunter's shared kill-credit selection is also cheaper. Hunter thunder sound playback is throttled during rapid procs; lightning visuals are unchanged. Proc chances, damage multipliers and kill-credit rules are unchanged.
- **Heavy Weapons Specialist:** optimized Armor Shred, Unstable Projectile, Lightning Ball, Overdrive and mark-expiry processing. The biggest Armor Shred change reduces repeated ability-level reads and ability additions/removals when rapidly attacking bosses already at their minimum armor, particularly with other armor reductions such as Muramasa. Ranked armor-floor correction is enabled automatically if its startup validation succeeds; the original correction remains as a fallback. Armor reduction and minimum armor rules are unchanged.

<details>
<summary>Performance test examples</summary>

Selected operation counts from matched source-level tests:

| Test scenario | Before | After |
|---|---:|---:|
| Aiolos Shard Spiral, 32 eligible stationary targets: contact-related native reads | 1,556,475 | 389,539 |
| Cosmos Galactic Stars, five stars and eight heroes: selected calls per second | 3,660 | 680 |
| Moran Overvoid, eight heroes and 16 illusions: selected calls | 315,686 | 128,446 |
| Sword Master Cold Fall, eight heroes and 16 other units: selected calls | 3,613 | 1,201 |
| Moran, phase 3, 160 small incoming hits/s: selected external calls/s | 2,400 | 960 |
| Hunter kill-credit selection, 3,000 paired cases: item charge reads | 36,636 | 8,960 |
| Already-floored Cosmos, 80 qualifying Shred hits/s: ability-level reads | 3,360 | 160 |
| Same Shred test: ability additions/removals | 709 | 160 |

The counts come from isolated before-and-after script replays, not measured FPS or CPU time. The 80-hit/s armor-floor test assumes ranked correction qualifies; it adds 80 ability-level writes and 80 ability-hide calls while leaving raw armor reads/writes unchanged. The original correction remains available as a fallback. The other skill examples measure the optimization independently of subsequent balance and mechanic changes. Armor-floor behavior was also checked in-game on a level 200 dummy and Cosmos with Muramasa.

</details>

**Known issue with two Growth Celestial Swords.** Enchanting one of two already-equipped, unenchanted copies may leave the weaker aura active. Unequip and re-equip the enchanted copy to refresh the aura; the stronger aura took priority after re-equipping in testing.

## Lab only

Armor floor testing: select a custom dummy, stop the damage sample and use `-lab floor dummy`. Check the active floor with `-lab floor status` or disable it with `-lab floor dummy off`.

[Report a bug](https://github.com/ConRelly/hote-new-dawn/issues/new/choose) · [Testing and lag screenshots](https://github.com/ConRelly/hote-new-dawn/blob/main/docs/TESTING.md)

New Dawn is free to play. If you'd like to help cover development costs, you can [support the map on Patreon](https://www.patreon.com/cw/conrelly). Thanks for playing and sending us feedback!

---

# Hero of the Empire: New Dawn 0.60b

[![Download map](https://img.shields.io/badge/DOWNLOAD%20MAP-238636?style=for-the-badge)](https://github.com/ConRelly/hote-new-dawn/blob/main/README.md#downloads)

Choose your version and get installation instructions on the [download page](https://github.com/ConRelly/hote-new-dawn/blob/main/README.md#downloads).

## 0.60b hotfix

- Fixed a late-boss progression issue that could leave players stuck after Death, Michael, Laika or Psychic Sheep. The next boss retains its original timer, and failed spawns are retried instead of losing progression.
- Aiolos and Moran now correctly appear only in Abyss, matching Alpha Predator, Cosmos and Sword Master (-challenge).
- Fixed related stronghold and Incarnation progression for overlapping late boss encounters.
- Normal and matching Lab updated. Legacy is unchanged. Use 0.60b for new matches.

## 0.60 update

A big update for New Dawn! Lots of new items, a much bigger Abyss endgame, and a bunch of changes to make playing and building your hero more comfortable.

## TL;DR

- 75 new Growth item variants and a new way to enchant them.
- Five new Final Bosses in Abyss. These are in a different league: more mobile, more chaotic, and packed with skills.
- **Major performance optimizations:** reduced unnecessary work during combat, item and HUD processing, plus a new optional `-meter` on-screen panel for lag screenshots (no file recording or export).
- Final Artifact can keep growing beyond its final form, and Kodo couriers can recycle unwanted Growth gear for Enchant credits.
- More Holy skill interactions and changes to existing heroes and items.
- Faster item hotkeys, Quick Cast from the Equipment or Belt, clearer tooltips and more useful UI.
- New match-start creep-moving settings, optional Ally Tombstones in Abyss, Secret Shop changes and many fixes.

The changes below are for **Warcraft III: Reforged** (HD or Classic graphics in the Reforged client). The older Legacy edition is maintained separately.

## Abyss: Growth items

Growth Levels are already part of New Dawn. This update adds 75 new Growth versions of existing items, with their own scaling effects and stats. The original items still exist.

- Growth versions may scale attack damage, attributes, armor, HP, regeneration, spell damage, healing, range, aura strength, shields, critical multipliers or other item-specific effects. Not every item scales the same things.
- Item descriptions distinguish base values from Growth scaling and display useful totals for equipped items, including spell power, damage, healing and range.
- Growth versions of familiar items can come from their existing sources in Abyss. Eligible items may be upgraded to Growth when a drop, recipe, shop purchase, quest or other reward is resolved. Original rewards remain when the conversion fails.
- Several items have unique actives, passives, cooldowns and acquisition paths. The original Classic version is not automatically changed to match its Growth version.

<details>
<summary>Show all 75 new Growth items and acquisition hints (spoiler)</summary>

**Abyss only.** Percentages are the Growth conversion chance after a successful original drop, recipe, purchase or quest reward, not the original drop chance. Direct boss pools drop Growth outright from eligible bosses. The original pool also has a rare Steal route (not Golden Sword, True Raven Sword or Heart of Osiris). Numbered recipes refer to the in-game **Hidden Recipes** list.

**Uncolored (1)**

- ![Uncolored](docs/changelog/colors/default.svg) Corrupted Sword (Growth) — *Special Shop / shop recipe (50%).*

**Green (20)**

All green items can be rolled through their Blacksmith recipes or obtained directly from the indicated boss pool. The lowest pool also has a rare repeatable-boss route.

- ![Green](docs/changelog/colors/20c000.svg) Adamantium War Maul (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Aegle (Growth) — *Blacksmith (10%): Heart Container + Sacred Sphere of Vitality + Atlas + Heart of Searinox recipe. Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Decapitator III (Growth) — *Blacksmith (10%): Decapitator II + Rune Axe + Assassin Lance. Direct Lv100+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Defender (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Divine Gloves (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Diviner Armor (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Elite Hell Grimoire (Growth) — *Blacksmith merge (10%). Direct Lv100+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Elite Rune Armor (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Elite Rune Gloves (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Elite Rune Shield (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Elite Rune Sword (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Figurine of Ultimatum (Growth) — *Blacksmith (10%): Figurine of Magnificence + Mystic Scroll of Strength + A. Ring + Scepter of Wisdom + Perfect Sapphire. Direct Lv100+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Genocidal Axe (Growth) — *Blacksmith merge (10%). Direct Lv125+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Golden Sword (Growth) — *Blacksmith (10%): Blessing Sword + Perfect Topaz. Direct Lv125+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Impale Armor (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Mana Crystal (Growth) — *Blacksmith (10%): The Pulsar + Greater Mana Talisman + Eidyia. Direct Lv100+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Mystic Figurine (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Necklace of Divinity (Growth) — *Blacksmith merge (10%). Direct Lv70–199 boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Shining Moon Armor (Growth) — *Blacksmith (10%): Moon Armor + Lavahand Gauntlets + Steel Armor + Quality Armor. Direct Lv100+ boss pool.*
- ![Green](docs/changelog/colors/20c000.svg) Unholy Crystal (Growth) — *Blacksmith (10%): Spiked Armor + Perfect Emerald + Perfect Ruby. Direct Lv100+ boss pool.*

**Blue (8)**

- ![Blue](docs/changelog/colors/0042ff.svg) Ares (Growth) — *Blacksmith (10%): Decapitator IV + Heart of Searinox (lvl 1) + Perfect Sapphire. Direct Lv125+ boss pool.*
- ![Blue](docs/changelog/colors/0042ff.svg) Blue Weapon (Growth) — *Hidden Recipes #5 (50%): Blue Deity + Final Weapon + Golden Helm recipe.*
- ![Blue](docs/changelog/colors/0042ff.svg) Decapitator IV (Growth) — *Blacksmith (10%): Decapitator III + Perfect Topaz. Direct Lv125+ boss pool.*
- ![Blue](docs/changelog/colors/0042ff.svg) ![Red](docs/changelog/colors/ff0000.svg) Glacial (Growth) Hell — *Hidden Recipes #10 (50%): Blue Deity + Volcanic Sword + Glacial Sword + Heart of Searinox recipe.*
- ![Blue](docs/changelog/colors/0042ff.svg) God's Guard Shell (Growth) — *Blacksmith (10%): Gods Atom + Sacred Guard Shell + Kratos. Direct Lv100+ boss pool.*
- ![Blue](docs/changelog/colors/0042ff.svg) Holy Veteran Armor (Growth) — *Hidden Recipes #12 (50%): Perfect Sapphire + Golden Helm + Veteran Armor + 90k gold.*
- ![Blue](docs/changelog/colors/0042ff.svg) Mithril Glaive (Growth) — *50% conversion on eligible boss drops, e.g. Guardian of Tides or Alduin.*
- ![Blue](docs/changelog/colors/0042ff.svg) Nosferatu Sword (Growth) — *Blacksmith (10%): Rune Sword + Nosferatu Fangs + Royal Emblem.*

**Cyan (17)**

- ![Cyan](docs/changelog/colors/00ffff.svg) Ancient Circe book (Growth) — *Hidden Recipes #21 (50%): Belphegor's Circe Book + upgraded Kan Staff + 25k gold.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Atlas Sky Holder (Growth) — *Hidden Recipes #4 (50%): Atlas + Divine Rune + Heart Container + Atlas recipe.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Byatis Scythe (Growth) — *Hidden Recipes #2 (50%): Byatis Coxa + Double Edge + Blue Deity + Heart of Searinox recipe.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Celestial Armor (Growth) — *50% conversion on eligible rare drops, including Divine Dragon.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Death Wand (Growth) — *Special Shop or Hidden Recipes #11 (50%).*
- ![Cyan](docs/changelog/colors/00ffff.svg) Eye of Horus (Growth) — *50% conversion on rare level 99+ drops, including Divine Dragon.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Final Deity (Growth) — *Hidden Recipes #6 (50%): Blue Weapon + Blue Deity + Final Weapon + Heart of Searinox recipe.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Gods Potion (Growth) — *Hidden Recipes #3 (50%): Lyra + Lora + Solea + Copla potions + 80k gold.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Golden Idol (Growth) — *50% conversion on rare level 100+ drops, including Belphegor and Lord of Fire and Ice.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Heart of Osiris (Growth) — *Psychic Sheep's Osiris drop (50% conversion) or direct Lv200+ boss pool.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Leonic Madness (Growth) — *50% conversion on rare level 100+ neutral enemy drops.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Nephthys Wing (Growth) — *Hidden Recipes #13 (50%): Wind + Dragon Wing + Zeral Amulet.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Prometheus Staff (Growth) — *50% conversion on rare level 100+ neutral enemy drops.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Runestone Armor (Growth) — *The Traitor quest reward (20%).*
- ![Cyan](docs/changelog/colors/00ffff.svg) Soul Reaper (Growth) — *50% conversion on eligible boss drops, e.g. Lord of Darkness, First Mage or Divine Dragon.*
- ![Cyan](docs/changelog/colors/00ffff.svg) Supreme (Growth) — *Special Shop or Hidden Recipes #1 (50%).*
- ![Cyan](docs/changelog/colors/00ffff.svg) Truth (Growth) — *Hidden Recipes #9 (50%): Rod of The Holy Star + Atlas + Gladiator Armor + Diamond of Knowledge (lvl 1).*

**Gold (4)**

- ![Gold](docs/changelog/colors/ffcc00.svg) Battle Hearth (Growth) — *50% conversion on eligible boss drops, e.g. Skeletal King, Pyromancer or Guardian of Tides.*
- ![Gold](docs/changelog/colors/ffcc00.svg) Commander's Voice (Growth) — *Hidden Recipes #20 (50%): True Commander Wish + Unholy Gloves + 22k gold.*
- ![Gold](docs/changelog/colors/ffcc00.svg) The Last Ultima (Growth) (lvl 3) — *Special Shop / shop recipe (50%).*
- ![Gold](docs/changelog/colors/ffcc00.svg) The Legacy (Growth) — *Hidden Recipes #8 (50%): Divine Rune + Heart of Searinox (lvl 2: All Stats) + Legacy.*

**Purple (2)**

- ![Purple](docs/changelog/colors/7777aa.svg) The Flammard (Growth) — *Guaranteed Growth evolution of Boss Hunter at 100 charges in Abyss.*
- ![Purple](docs/changelog/colors/7777aa.svg) True Raven Sword (Growth) — *Blacksmith (10%): Elite Rune Axe (Rune Axe + Perfect Topaz) + Raven Sword (Forgotten Village, refuse the Elder's gold). Direct Lv200+ boss pool.*

**Red (5)**

- ![Red](docs/changelog/colors/ff0000.svg) Dragon Plate Armor (Growth) — *Alduin's Dragon Plate Armor drop (50% conversion).*
- ![Red](docs/changelog/colors/ff0000.svg) Dragonbane (Growth) — *Hidden Recipes #16 (50%): Artemis Knowledge + Tizona + Heart of Searinox (lvl 2: AGI) + Dragon Slayer + 155k gold.*
- ![Red](docs/changelog/colors/ff0000.svg) Hell Scythe (Growth) — *Special Shop or Hidden Recipes #14 (50%).*
- ![Red](docs/changelog/colors/ff0000.svg) ![Gold](docs/changelog/colors/ffcc00.svg) Mugen (Growth) (lvl 2) — *Special Shop or Hidden Recipes #7 (50%): Mugen (lvl 1) + Bloody Katana.*
- ![Red](docs/changelog/colors/ff0000.svg) Muramasa (Growth) — *Artifacts worth collecting quest reward (20%).*

**Black (18)**

- ![Black](docs/changelog/colors/000000.svg) Archangel (Growth) — *50% conversion on rare level 100+ neutral enemy drops.*
- ![Black](docs/changelog/colors/000000.svg) Black Deity (Growth) — *Hidden Recipes #15 (50%): Red + Green + Blue Deity (150k gold actual fee).*
- ![Black](docs/changelog/colors/000000.svg) Darkness Mask (Growth) — *50% conversion on eligible boss drops, e.g. Lord of Darkness, Earth and Storm Elementalist or Psychic Sheep.*
- ![Black](docs/changelog/colors/000000.svg) Death Scythe (Growth) — *Lord of Darkness's Death Scythe drop (50% conversion).*
- ![Black](docs/changelog/colors/000000.svg) Death's Contract (Growth) — *50% conversion on rare level 110+ neutral boss drops.*
- ![Black](docs/changelog/colors/000000.svg) Deathless (Growth) — *50% conversion on eligible rare boss drops, including Belphegor, Omega and Divine Dragon.*
- ![Black](docs/changelog/colors/000000.svg) Doombringer (Growth) — *Scroll recipe (10%): Rune Sword Recipe + Eye of Horus + Runestone Greatsword (10+ charges) + 250k gold. Direct Lv200+ boss pool.*
- ![Black](docs/changelog/colors/000000.svg) End Bringer (Growth) — *Mission reward (20%) or Hades's End Bringer drop (50% conversion).*
- ![Black](docs/changelog/colors/000000.svg) Eradication Relic (Growth) — *50% conversion on eligible boss drops, including Hades or Omega.*
- ![Black](docs/changelog/colors/000000.svg) Fearless (Growth) — *Choose from Ancient Relic (50% Growth).*
- ![Black](docs/changelog/colors/000000.svg) God Slayer (Growth) — *50% conversion on rare level 98+ neutral enemy drops.*
- ![Black](docs/changelog/colors/000000.svg) Heavens (Growth) — *Choose from Ancient Relic (50% Growth).*
- ![Black](docs/changelog/colors/000000.svg) Nirvana (Growth) — *50% conversion on rare level 116+ neutral enemy drops or Laika's Nirvana drop.*
- ![Black](docs/changelog/colors/000000.svg) Riddle of Onyx (Growth) — *Ninja bounty reward (20%).*
- ![Black](docs/changelog/colors/000000.svg) Sharis Starfire (Growth) — *50% conversion on rare level 115+ neutral enemy drops.*
- ![Black](docs/changelog/colors/000000.svg) Spear of Gods (Growth) — *50% conversion on rare level 120+ neutral enemy drops; Divine Dragon is another source.*
- ![Black](docs/changelog/colors/000000.svg) The Pulsar (Growth) — *Kel'Thuzad bounty (20%) or rare level 98+ neutral enemy drops (50% conversion).*
- ![Black](docs/changelog/colors/000000.svg) Undefeated (Growth) — *Choose from Ancient Relic (50% Growth).*

</details>

### Enchanting

- Growth items can now have an enchant rank. Each rank adds another 10% of the hero's Growth Level to that item's effective Growth, rounded to the next whole point where necessary. At +10, the item uses twice the hero's Growth Level for its scalable effects.
- Enchant rank belongs to the individual item, not the hero or inventory slot. Two otherwise identical items can have different ranks.
- Enchantments can appear on eligible rewards. There are several successive roll brackets, so high-rank drops are much rarer than low-rank ones.
- Use Enchant in the Equipment window or type `-enchant` (short version: `-ench`) to spend credits and upgrade a chosen Growth item one rank at a time. The table caps at +10. Equipped and Belt items can both be selected.
- Enchanting does not replace the original item copy or spend credits when the transaction fails.

- In Abyss, buy a Kodo Beast courier from the Mercenary Camp and use its Recycle action on eligible Growth items. Confirm an item to trade it for 0.2–1 Enchant credits depending on the item. Fractional credits accumulate; credits are only spent when an enchant succeeds.

### New sources and rewards

- One-time bosses from level 70 onward can award additional Growth loot; the chance scales with their level. Stronger bosses draw from higher-tier loot pools.
- Repeatable bosses have a slower, separate chance curve to prevent repeat farming from overtaking other progression.
- Eligible level 200+ bosses have an additional guaranteed roll from the higher-tier Growth pool, excluding the lowest tier. Shared family allowances still apply, so a depleted pool does not award duplicates.
- Successful eligible Blacksmith merges have a 10% chance to produce a Growth version, with no free enchant rank or boss-drop allowance consumed.
- Several original Black item drops, special shop purchases, secret recipes and quest/bounty rewards now have Growth variants. Some have separate enchant odds or exceptions.
- Ancient Relic chooses its item before the Growth conversion is rolled.
- Steal can rarely award a Growth item from an eligible boss's loot pool in Abyss. Ordinary Steal still works on a miss.
- New endgame reward routes and Enchant credits give more reason to fight optional encounters and cooperate, without requiring every player to be standing together when the reward is settled.

## Five new Final Bosses (Abyss)

The endgame has five new Final Boss encounters, and they really are a different league from the old final bosses. Expect energetic, mobile fights with a lot of skills, much more chaos and distinct phases and visual warnings. Some can even be active at the same time, with their own combat state.

<details>
<summary>Final Boss names (spoiler)</summary>

- Alpha Predator
- Sword Master
- Moran
- Aiolos
- Cosmos

</details>

- New encounters feature more varied attacks, charges, jumps, knockbacks, pulls, phase transitions, warnings and impact effects.
- The Sword Master challenge lasts seven minutes. The team earns rewards based on progress; the challenge does not require the entire team to stand next to the boss to receive a reward. Dead players' qualifying experience rewards are applied when they can receive them.
- Additional boss health, damage and defenses adapt to difficulty and phase, with minimum armor safeguards against extreme armor-reduction builds.
- Existing late bosses, including Hades and the Incarnation of the Dark, received combat and progression changes. The Abyss Incarnation earns experience and can spawn with a randomized set of Growth items.
- After Aiolos falls, the enemy base cannot hold up the endgame indefinitely. The next encounters can advance even if the remaining enemy base or Incarnation is left alive for too long.

### Existing boss reworks

- **Hades:** reduced his old attack-start life drain from 100% of his missing HP (potentially millions of unavoidable HP loss before the attack landed) to 30,000 plus 0.03% of his missing HP per attack start, including at full health. His base weapon interval changed from 3.5s to 1.8s, with another 3 native attack-speed percentage points per 1% HP missing (normal attack-speed caps and slows still apply). He also has a dodgeable anti-kiting Blink with a visible ground warning, followed by a normal attack if he can reach the target safely.
- **Gold Bahamut:** removed the old attack-start life drain that could take away millions of HP before an attack even landed. It is replaced with weapon Rage. Each 1% of missing HP adds 5% weapon damage on a landed attack (3.5x at half HP), including native critical hits, before normal defenses. The old automatic +100 armor and forced attack order from the drain are gone. Base stats and native attack speed, critical strike and Spell Shield remain unchanged.

### Combat and anti-stalling changes

- Bosses respond to damage from beyond their normal acquisition range. Long-range item auras or spells no longer provide a reliable way to damage a boss without drawing a response.
- A boss that cannot reach a valid opponent eventually disengages and recovers rather than being held in combat forever by remote damage.
- Engaged player-owned fighters can be treated as real combat threats. Bosses may use their full normal skill kits against them when no player hero is available; idle buildings and unrelated NPCs are not promoted to hero targets.
- Blocked attacks still count as actual combat contact. A heavily armored tank or summon cannot indefinitely stall a boss just by absorbing attacks.
- Aiolos and Cosmos can fly over ordinary terrain obstacles and cannot be boxed in by walls or buildings. Their charges travel directly to valid landing points, rather than trying to path around the map.
- If they survive their 30-minute grace period, Aiolos and Cosmos march toward the Castle. They gain 20,000 attack damage every completed minute after that grace period.
- During the siege they can use an enlarged global charge against living player heroes anywhere on the map. After the fight ends, they can return to the point from which they left and continue marching instead of slowly walking back across the map.
- Global charge is separate from the ordinary combat charge. It cannot be used against player-owned non-hero fighters, and the siege boss still fights its current opponent and attacks the base when appropriate.
- Improved targeting allows several newly added bosses to fight simultaneously without interrupting another boss's skills, phase timers or cleanup.
- Several visual impact indicators now match their actual damage radius more closely.
- Time Freeze suppresses several major scripted recovery and regeneration effects for the duration of the freeze. This is not a blanket disable of every source of healing.

## Items and hero balance

There are extensive balance changes to individual items, especially in Abyss. Major item changes include:

- **The Flammard:** reworked Devil's Wrath and its attack sequence, with level-based damage and a temporary combat window.
- **Hell Scythe:** revised armor reduction and the separate high-level-target armor-break effect.
- **Death Wand and The Last Ultima:** revised Growth damage and range behavior, with distinct damage types and clearer active-effect values.
- **Sharis Starfire:** shared Lunar Starlight skill-bar access, Growth-specific cooldown and aura scaling, and fixes for mixed item copies. Chronos now also refreshes the eligible equipped Growth Sharis Starfire cooldown.
- **Pulsar and Mana Crystal:** scaling damaging auras, with Pulsar's physical-damage block and clearer effect/range information.
- **Mugen II, Eye of Horus, True Raven Sword, Mithril Glaive and Doombringer:** scaling critical damage or weapon effects with clearer current multipliers.
- **Muramasa and Mithril Glaive:** permanent attack-damage reductions on their eligible targets; Muramasa also has its armor-transfer mechanic.
- **Celestial Armor:** Spell-damage defense and a spell-block active.
- **Golden Idol, Heart of Osiris, Dragonbane and Prometheus Staff:** scaling summon, aura, recovery or resource effects.
- **Elite Rune Sword:** clarified Bash damage type and retuned the Growth Bash.
- **Decapitator and Ares:** only the strongest eligible strike passive applies; Growth variants take priority over ordinary copies. Their active abilities remain separate.
- **Riddle of Onyx:** fixed the unintended extra inventory ability.
- Several damage effects now hit valid flying units, including Pulsar, Mana Crystal, Cutter, The Last Ultima and Glacial Hell, rather than allowing flying encounters to ignore otherwise applicable attacks.

Routine coefficient changes are reflected in the in-game item descriptions. Secret recipe ingredients and exact drop locations are intentionally not listed here.

### Final Artifact

- Final Artifact can now absorb the lower Sapphire Gem forms and keep gaining ranks. Some drops and Steal rewards that formerly gave a completed Final Artifact now give Sapphire forms to feed its progression instead.
- Every additional gem point grants three independent random bonuses: a percentage passive, a flat stat bonus and an improvement to Diamond Hardness. Different copies can develop quite differently.
- The item tooltip shows its actual rolled stats, including attack, attributes, armor, physical and spell boosts, movement, evasion, HP regeneration and current active effect.
- Move speed, evasion and percentage regeneration have caps. Once a capped passive is reached, future rolls are distributed among the remaining eligible outcomes.
- The Shady Shop’s Sapphire Gem Grinder can withdraw a Perfect Sapphire from a sufficiently upgraded artifact. Reabsorbing withdrawn points restores their original bonuses, rather than rerolling them.

### Holy items and hero skills

- Holy items and eligible skills have more interactions. Depending on the skill, successful Holy casts can grant permanent stats, damage, charges or other bonuses. Effects were expanded or reworked for Feral Spirit, Hell Magma, Unstable Magic, Debilitating Curse, Haunted Curse, Alpha Lightning, Sword and Shield, Build Flak Cannon, Flame Strike, Chain Splash, Cleanse Healing Wave, Death Soul, Eclipse, and Shock, alongside Berserker's Hidden Power and Maim.
- Holy Defense, Brigandine and Sacred grant stronger permanent HP gains; Sacred can also grant permanent HP on use.
- Holy Staff and Bow have revised growth and buff effects.
- The **Holy ?** hover panel shows relevant accumulated gains. Holy Staff grants its skill interactions from the Belt, but its equipped-only stats and level-up bonuses still require Equipment. Its active can be cast from the Belt.
- Hidden Power's skill tooltip now updates with the current charge count. Holy can grant extra charges, while Holy Maim gives +6 permanent Strength.
- **Power Release:** permanent rewards continue beyond the old combined release-charge cap.
- **Fate:** damage scales with hero Growth and accumulated stacks. Successful Fate casts add a damage-only stack; above 1,000 stacks, Fate gains global range and attempts a safe blink behind its target.
- **Alpha Lightning:** the chain can continue to a valid nearby target even if a linked Death Wand hit kills the first target.
- Berserker's Cutter has been reworked into a mobility and combat skill with a landing effect and temporary cleave window.
- Heavy Weapons Specialist now participates in Swap Ability. Its four ordinary native skills can be borrowed; its own Overdrive can be replaced, but cannot be borrowed by other heroes. The Admiral attack-cooldown ultimate is not available to the Specialist.
- Swap Ability now names the conflicting skill when a pairing is not allowed, rather than giving only a generic warning.
- Assassin Mastery gains from eligible one-time boss encounters have been adjusted to use actual participation and the required learned rank.
- Many other skill tooltips, damage types, proc descriptions and cooldown values have been corrected.

## Match setup and progression

- The Abyss setting now explains its main rewards and challenges in a clearer color-coded tooltip: Growth gear, enchanting, extra boss loot, Final Bosses and the optional Ally Tombstones. Its difficulty multiplier still applies only to eligible neutral creeps and bosses.
- **Move kills:** the host can select 2–20 kills in steps of two for Classic pace; Turbo uses half that number. Each creep unlocks individually for each player after that player or their units kill it enough times. The chosen rule is fixed for the match.
- **Move here** moves eligible dead creeps to the current spot and saves that spot. **To saved** moves them back to the saved spot from anywhere. Once personally unlocked, other players' later kills can make that same creep available to you. Existing respawn timers do not reset.
- With Abyss enabled, the host can optionally enable **Ally Tombstones**, allowing teammates to revive fallen heroes at their tombstones. Empire's Bank can spend shared gold on rescue-time upgrades, decreasing the help time from 20 to 9 seconds. It starts with ten 70,000-gold upgrades and a final 500,000-gold upgrade. Help time is halved during a live Sword Master challenge.

## Secret Shop and economy

- Time Manipulation clocks extend the next Dark Force boss countdown by five minutes per purchase.
- The Secret Shop starts with one clock available, then gains one more every 12 minutes, regardless of whether anyone buys them.
- There are only ten clocks total in a match, not an endlessly refilling stock.
- The first costs 40,000 gold, and each purchase raises the next price by 20,000, up to 220,000 gold.
- The five existing book offers have 12 copies each.
- **Worker Mine XP:** reduced the previously high base XP rates. At the final mine tier in Solo mode, a Worker mine now generates one level's base XP requirement over 6 minutes (previously 2.5), while a borrowed mine takes 13 minutes (previously about 5.6), before XP bonuses. Gold income, tier scaling and Team XP sharing rules are unchanged.
- Dragon Blood is no longer sold by `-RITE` / `-RITEALL`; Vampire Blood remains protected.
- Several quest reward, experience and progression issues have been addressed, including duplicate payouts and incorrect reward recipients.

## Interface and controls

- **Item Quick Cast.** Enable it separately for any of the six equipped slots in the Equipment window. It stays off unless you enable it. Supported targeted items can be cast directly on a valid hovered unit, from Equipment or Belt. Normal targeting remains available when Quick Cast is off or no valid target is found.
- **Item hotkeys.** Faster, more consistent activation, improved target selection and fewer unnecessary inventory or UI updates. Existing cooldown, resources, cancellation and ownership rules are preserved.
- **Tooltips.** Improved normal and Compact displays, damage-type colors, formula readability, actual equipped-item values, separate Growth information, and descriptions for many effects that previously omitted their scaling or showed outdated values.
- Better Enchant selection and Equipment/Belt handling. The `-ench` shortcut opens the menu in both HUD styles.
- Type `-help` for the useful public commands, including `-meter`; categories `-help 1` through `-help 5` list the more specific commands. The game also reminds players about `-help` at match start.
- Clearer Swap Ability rejection reasons and Holy gain information.

## Performance and stability

- Reduced redundant work in HUD refreshes, item and ability processing, Swap Ability and other frequently used systems.
- Maintenance improvements preserve existing timings and combat behavior rather than removing effects or reducing the rate at which they update.
- Improved independent boss encounter management, cleanup and safe return behavior.
- The optional public `-meter` panel tracks checks per game second, event counts, peaks and short bursts while visible. Type it again to hide the panel and stop sampling. Use `-meter 0` through `-meter 100` for background transparency; the default is fully transparent. It is useful for screenshotting a lag spike, not an FPS recorder. It cannot show history from before it was enabled.
- The old performance recorder is retired in the new Reforged version.

<!-- Final packed public profile passed offline gates, including the public viewer and no private Lab/benchmark/export entry points. No numerical FPS improvement is claimed. -->

## Legacy 0.58b (separate release)

The new Reforged content above is not part of Legacy.

- Chronos can reset other abilities, but cannot bypass its own shared item cooldown.
- Riddle of Onyx no longer grants an unintended second inventory.
- Berserker Holy bonuses: extra Hidden Power charges and +6 permanent Strength from Maim.
- Power Release now continues to grant its rewards beyond the old combined charge cap.
- Fate scales with Growth and accumulated stacks, and gains global range and a safe blink above 1,000 stacks.

<!-- Separate Legacy archive passed both compatibility compiler targets and packed-member verification; native play not run. No Reforged content included. -->

## Downloads and community

- [Download New Dawn 0.60 (Reforged)](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.60/HOTE.New.Dawn.0.60.w3x)
- [Download New Dawn 0.60 Lab (development and testing)](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.60/HOTE.New.Dawn.0.60.Lab.w3x)
- [Download New Dawn Legacy 0.58b](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.58b-legacy/HOTE.New.Dawn.Legacy.0.58b.w3x)
- [Project and community](https://github.com/ConRelly/hote-new-dawn)
- [Optional support on Patreon](https://www.patreon.com/cw/conrelly)

The map remains free for everyone.

## 0.60 in numbers

A few fun numbers from behind the scenes:

- **R362** was the final numbered development Lab checkpoint before 0.60. Hundreds of iterations went into getting here.
- **30+ different development builds** with documented hands-on playtest feedback from the map developer. Many had multiple separate item, hero, boss or interface checks. Individual live tests ranged from about five minutes to 30+ minutes, including loading and preparation. The total number of matches and hours was not tracked.
- **75** new Growth item variants and **5** new Final Bosses.
- **1,813** balance fields verified during the final development Lab checks.
- **15** performance optimization batches across **37** script functions.
- **122,728** automated, modeled verification cases for the performance changes alone. That's before counting the other feature checks and actual playtests.
- **3,120** packed map entries compared across the three release builds (Normal, Lab and Legacy), each checked with two compiler targets.

These are development and verification numbers, not FPS benchmarks. Thanks to everyone who played, tested and sent feedback along the way! :)

---

# HOTE: New Dawn 0.58

Enjoying the map? [Support New Dawn's ongoing development on Patreon](https://www.patreon.com/cw/conrelly). Thank you for playing!

[Project home](README.md) · [Release history and downloads](https://github.com/ConRelly/hote-new-dawn/releases)

## Fixes

- **Reforged Custom HUD inventory.** Equipped-item icons display again. In 0.57b, the icons could be blank while their Ready or Passive labels still appeared.
- **Reforged Custom Full skill bar.** Hero, bonus, and swapped skills are grouped on the left. Move, Stop, Attack, Patrol, and Hold Position are grouped on the right, including after the hero maxes their native skills.
- **Reforged Learn menu.** Skill buttons keep their positions when you learn a skill for the first time. You can spend several saved points without the neighboring skills shifting. The cancel button can still move.
- **Delayed match crash.** Disables the two inherited delayed awards that spawned a Swordsman and handed it a Tome of Experience in Reforged and Legacy.
- **Heavy Weapons Specialist.** All four forms now display the stock Marine model and portrait in Reforged Classic graphics. HD uses the custom model.
- **Creep souls.** The Move Spawns hint appears on each player's first relocation unlock of the match. Later unlocks still update the relocation counts.
- **Command guide.** The in-game guide removes obsolete startup shortcuts for pace, difficulty, EZ gold, and lane layout. Select these settings in Match Setup.

## Match setup

- **Abyss.** The host can enable Abyss with any combination of General and Boss difficulty. Eligible neutral enemies and boss encounters gain 2× max HP and weapon damage through encounter level 90, and 1.5× from level 91. Ordinary lane creeps, towers, and attack speed use their selected-difficulty values.
- **Starting gold.** EZ now has six levels, from 0 to 5, and includes the General and Boss difficulty gold. Level 0 keeps the original base, and level 5 gives the old full payout. On Hell/Hell, level 1 starts at 10,000 gold.
- **Wind Boots I.** Each player's first hero receives one pair when both difficulty settings are at Hell and EZ gold is set to 5.

## Heroes and gameplay

- **Blademaster — Rush and Slash.** Adds one slash for every full 500 Spell Power at cast, on top of the rank-based slash count.
- **Priest — Holy Light.** At rank nine, heals for 5,000 HP plus 8% of the target's missing HP plus 1.5× Spell Power.
- **Medivh and Ancient Wizzard — Blaze and Interfici.** Both spells scale with Spell Power. Blaze also scales with Growth Level and reaches 20× Spell Power plus 1,000× Growth Level, on top of its flat damage at rank nine.
- **Medivh and Ancient Wizzard — Alpha Lightning.** Damage grows on each jump. At rank nine, the first hit adds 5× Spell Power and the 16th adds 80×. Updated tooltips show first and late hits.
- **Medivh and Ancient Wizzard — Final Wisdom.** Combo hits scale with current Spell Power and the sum of participating spell ranks. The finisher rolls a 1× to 5× multiplier and adds a separate hit for 9% of the target's maximum HP. The temporary Intelligence grant remains.

## Legacy edition

- The Legacy map uses the original Warcraft III interface with a native Match Setup dialog. It includes Abyss, Growth Levels, Lycan with the Dire Wolf model, and the ported hero balance changes. Assassin's Execute scales with Growth Level and has a 2% passive crit at rank four.
- Type `-growth` after choosing a hero to see actual level, Growth Level, total XP, and the next-level growth multiplier.
- Use Move Spawns on the Horn of Cenarius Pedestal or type `-mc` to move spawns to your hero and `-mcs` to use your saved spot.
- The Custom HUD, Swap Ability, and Heavy Weapons Specialist are Reforged features. The Legacy gameplay port was playtested on Frozen Throne 1.28.5.

The Reforged Lab includes `-waves` to report opening wave times, lane counts, and the first lane boss.

# HOTE: New Dawn 0.57b

0.57b is a maintenance release for Warcraft III: Reforged. These changes apply to the regular map and the Lab.

## HUD and controls

- **Choose your starting HUD.** Every player can pick Custom or Classic in the setup panel. Custom is selected by default. Use `-hud on` or `-hud off` to switch during the match.
- **Classic HUD restoration.** Switching from Custom restores the stock minimap, inventory, and hero details. On the first switch with your hero selected, damage, armor, and attributes line up automatically. The Swap button appears above the Classic command card when Swap Ability is enabled.
- **Skill numbers.** Skill ranks and the unspent-point count on the red **+** button stay readable when switching between Custom and Classic.
- **Hero Ability Book.** Hovering over a skill card no longer makes the mouse pointer flicker.
- **Compact and Belt.** Hidden buttons stay off screen to reduce stray cooldown squares. Repeated Compact shared-order and Belt action warnings are limited to once every 8 seconds per warning. The passive-item message is limited to once every 2.5 seconds.

## Gameplay and items

- **Neutral camps.** Neutral creeps are woken when the match starts so affected camps aggro on their first spawn.
- **Heart of Devil.** Hovering over the item on the ground now shows **+666 to all stats**.
- **Swap Ability.** The Worker's **Build Town Hall** uses an Ultimate slot.
- The in-match scoreboard now displays **New Dawn 0.57b**.

The Classic HUD's blue fill can still be smaller than the skill icon. A stray cooldown square can occasionally appear near the upper-right corner in Custom Compact. [Known issues](https://github.com/ConRelly/hote-new-dawn#known-issues)

# HOTE: New Dawn 0.57

New Dawn continues Hero of the Empire from Darky 0.56c. These are the changes included in the 0.57 release for Warcraft III: Reforged.

## Match setup and Turbo

- The host gets a pregame panel for **Classic or Turbo**, **General difficulty**, **Boss difficulty**, **extra starting gold (EZ)**, **all lanes or a single lane**, **Swap Ability**, and **team missions**. Players can hover over choices to see their effects, mission objectives, and rewards. The host can also enter a mission code before pressing **Start**.
- The setup panel lists the nine completable original team missions plus **No mission**. The host locks the selection when starting the match.
- General and Boss difficulty are set independently. Each tier above Normal adds **5,000 gold per player**, so Hard/Hard adds 10,000 and Hell/Hell adds 30,000. With EZ on, each tier also adds **20% of the EZ base**. Starting gold before difficulty bonuses is **1,980 Classic / 3,960 Turbo**, or **10,000 Classic / 11,980 Turbo** with EZ on.
- When both difficulties are **Hard or higher**, each player gets **Wind Boots I** once, on their first hero.
- Turbo starts lane waves and scheduled bosses at **1.5× the Classic pace** and grants **2× XP, eligible gold, and eligible permanent progression**. The progression bonus includes reviewed item stacks and lasting cast, use, consumption, and level-up awards. Revival, ordinary respawns, and ability cooldowns use their normal timing.
- Six free waypoints are available in Turbo. Bring your living hero within **350 range**, then select the waypoint or type `-teleport` to choose a destination.
- Match startup loads shared resources before setup. The selected lane waves and first boss countdown start after **Start**, including when the host leaves the setup panel open.

## Swap Ability

The host can enable **Swap Ability** at setup. Use `-swap` to browse eligible skills by hero. The catalogue includes **479 eligible skills** from the existing roster, including distinct skills from alternate hero forms.

| Higher of General and Boss difficulty | Replacement allowance |
| --- | --- |
| Normal | None |
| Hard | 1 Normal |
| Very Hard | 2 Normal |
| Hell | 1 Normal and 1 Ultimate |

- If **both** difficulties are Hard or higher, you also get **one bonus Normal skill** without giving up a skill. If **both** are Hell, the bonus can be an Ultimate.
- Giving up a skill refunds the points spent on its ranks. Replacement and bonus skills spend ordinary skill points and use their original hero-level requirements. The menu checks incompatible ability orders and hero-exclusive skills before acquisition.
- Excalibur and other attack-type changes preserve the hero's skill-point budget, including learned borrowed and bonus skills. Points for reset ranks are refunded, and excess points are stored when the native point pool is full.
- Permanent rewards already earned from eligible skills stay with the hero after giving up the skill. This includes permanent bonuses from **Armor Up / Mega Heal**, **Guard Stance**, **Steel**, and **Crafting Weapons**, subject to each skill's own rules.
- **Dwarf Stamina**, the Child martial artist's **Berseker**, and the Dark Knight's permanent kill-damage skill use an Ultimate slot. The two kill-damage skills grant **+1 base damage** per qualifying kill. **Jaina's Amplify Magic** uses a Normal slot. **Specialist Overdrive** is exclusive to the Heavy Weapons Specialist.
- Borrowed **Dante** can change form with `-dantemode` on a **60-second** switch cooldown.

## Hero progression

- The hero level cap is **200**, with a flat XP cost per level from level 60 onward. Matches can still end before level 60.
- **Growth Level** starts at 1. Level-ups through 19 add **1**, levels 20–29 add **2**, levels 30–39 add **3**, and the weight rises by one each decade. Hero level **24** gives Growth Level **29**, and hero level **60** gives Growth Level **165**.
- Growth Level affects attribute gains, eligible item and passive rewards, and the level-based portions of **Spell Power**, damage, and healing. Actual hero level governs skill unlocks and level requirements. The original separate post-40 attribute rolls still apply.
- Hover over the hero's level badge to see actual level, total XP, Growth Level, and the next growth multiplier. From level 40 the tooltip also explains the bonus attribute rolls that begin at 41.
- **XP books** keep the early-level reward formula. From level 47 the base reward is **30% of one level's XP cost**, up to **525,000 XP** from level 60. Centaur Impaler earns the same book reward as other heroes. Chronos retains its own cooldown rules.

## HUD, inventory, and combat feedback

- Type `-hud` to switch between the original interface and the custom HUD. The custom layout includes the skill bar, status icons, level and XP, attack and armor, current attributes, mana regeneration, and a **Character** panel for combat stats and bonuses.
- **Compact** tucks away ordinary orders while keeping the hero's skills accessible. Learning and spellbook views expand when needed. **Passives** can display learned and granted passive skills, and the skill bar shows acquired active skills and the current Gem.
- The **Equipment** panel adds a six-slot **Belt** alongside the equipped inventory. Toggle trays with **Tab**, use slots with **1–6**, or transfer with **Shift + the slot key**. The belt shows item tooltips, charges and cooldowns. Supported stored actives can be used through temporary equipment, including channelled teleports. Stored passives apply when equipped.
- The **Keys** panel lets you customize HUD shortcuts. The native **Menu** remains accessible during pause, and **F11** opens Allies in the custom layout.
- The stock-size minimap can move among **four corner presets** or be hidden. The controls follow it and tooltips open inward.
- Owned illusions show their remaining duration. Enemy and other non-hero selections show their native unit level when available.
- **Compact damage text** is on by default. Switch to **Full** in Character or use `-damage compact` / `-damage full`. Compact groups matching hits and keeps ordinary damage, **Echo**, and **Echo ×10** separate. Damage popups spread in three directions and last **2.5 seconds**. Clean Cut uses **K/M/B** formatting.
- Updated tooltips show per-rank values, distinguish active and passive effects, and display live quantities such as Illidan's trophy count and mine income.

## New heroes

- **Lycan** joins the Strength roster with **Maul**, **Bleed**, **Instinct**, **Howl**, and **Apex Evolution**. Maul leaps to an enemy, stuns it, and applies a temporary max-HP wound. Bleed scales with Lycan's stats, the triggering hit, and the target's current HP. Instinct can dodge qualifying attacks and hostile spells. Howl buffs attacks and supports right-click autocast. Apex Evolution grants Strength, Agility, and healing on qualifying hits. Lycan has a dedicated portrait, biped attacks, and a quadruped gallop in Reforged HD. Classic graphics use the original Dire Wolf.
- **Heavy Weapons Specialist** joins the roster with plasma attacks, **Armor Shred**, **Unstable Projectile**, **Lightning Ball**, **Energy Shield**, and **Overdrive**. The base form starts at **9–15 attack damage** and basic plasma bolts travel at **2,850** units per second. Unstable Projectile pierces, has a **0.25-second** proc interval, and can have two shots in flight. It deals armor-bypassing damage equal to the target's armor before Armor Shred multiplied by its current Armor Shred amount, with a minimum multiplier of **10**. Overdrive improves attack speed, with **10/20/30/50%** less basic-attack damage by rank. The corresponding item forms preserve the heroes' skill progression.

## Hero skills and balance

### Illidan

- **Demonic Reflexes** adds a separate physical strike every fourth landed attack on the same enemy, or every third during the ultimate. At rank 9 it starts at **3×** the triggering hit and adds **0.04× per trophy**. Bonus attack damage and item criticals count. The guard reduces one incoming attack or spell hit by up to **60%**, or **90%** with both Reflexes and the ultimate maxed.
- Boss participation awards trophies after **six landed hits or 5% of boss max HP dealt**. Bosses at levels **75–91** grant one trophy, and level **92+** grants two.
- **Life Steal** grants permanent Strength per Growth Level in addition to lifesteal. Rank 9 adds a **15%** Life Drain proc that deals and heals **10% of max HP + trophies × Growth Level**.
- **Demonic Speed** grants up to **+200% temporary attack damage**. **Rain of Fire** scales each bolt by **current Strength × rank**, fires **14 bolts** at rank 9, and grants **1 permanent Strength per 500 Spell Power** per cast. **Killer Instinct** doubles its attack bonus at **5,000 Spell Power** and adds **1% temporary Spell Power per Growth Level**.

### Blademaster and sword skills

- **Rush and Slash** jumps between nearby enemies and can repeat strikes on a lone target. The caster is invulnerable during the sequence. Each slash includes a weapon hit plus **2 × rank × Agility + Spell Power**.
- **Sword Mastery** rank 9 can trigger three afterimage strikes on a landed attack. Each echo adds **Agility × Growth Level** to a weapon roll, has its own **10% chance for a 10× critical**, and can queue another chain at **5%**.
- **Clean Cut** uses Growth Level for all three damage rolls and shows the rank-nine debuffs and damage range in its tooltip.
- **Tornado** launches **1/3/6/9** ricocheting tornadoes after the opening spin. Contact damage uses **Spell Power + Agility + Movement Speed × Growth Level** and can hit magic-immune ground targets. Each hit marks its target for **+30% of base damage** on later hits from the same cast. Distant killing blows award XP to the caster.
- **Bash** adds **rank × Spell Power** on its native proc. **Shockwave** deals **2 × rank × Spell Power** along the line and keeps its separate Strength-based hit and stun.

### Other hero and skill changes

- **Assassin Execute** uses a base **10×** critical multiplier plus a rank-scaled Growth Level term. Its empowered hit cannot miss from rank 2. Rank 4 uses **10 + Growth Level** and adds a **2% native passive critical**. Warcraft's Accurate Probability option is enabled for the map.
- **Priest Holy Light** heals and cleanses. At rank 9 it has global range, a **7-second** cooldown, and heals **5,000 HP** plus **8% of missing HP**, with the bonus capped at **1.5× Spell Power**. **Keeper Solar Beam** scales area damage with Spell Power and slows enemy movement and attacks.
- **Divine Toughness** includes **20% of Agility** in its temporary Strength bonus and end heal. **Meditation** adds up to **27% of maximum mana** to its healing. **Entomb** adds an upfront heal of **2 × rank × current armor** before channel healing.
- **Battle Knowledge** adds up to **30% XP gain** alongside attack speed. **Uncommon Power** grants permanent attributes as new Growth Levels are earned, reaching **+6 Strength / +2 Agility / +2 Intelligence per Growth Level** at rank 9.
- **Dwarf Stamina** earns its permanent HP, mana, and attack bonuses on hero growth. **Ultimate Strength** adds **25% of Spell Power** to its Strength grant. **Adrenaline Control** combines with attack-type changes and Excalibur's flat attack-cooldown reduction.
- **Hidden Power** cultivation survives attack-type resets. Released stats stay with the hero, and **Fate** uses the total of released charges.
- **Critical Attack** rank 9 always procs and cannot miss, keeping its flat damage bonus. **Critical Strike** shows the correct nine ranks in learning and Swap. **Howl** lasts up to **12 seconds** with a shorter casting interruption.

## Worker, mines, and Titans

- **Mine XP** switches between Solo and Team via the mine's button or `-minexp`. The tooltip shows the owner's current rates and the per-ally share. XP follows the owner's level and the next-level XP cost. Team mode gives each living allied hero one-third of the solo rate before personal bonuses.
- **Pure Gold** pays **250 gold/s for Worker** at full tier, including all four weapon forms, or **125 gold/s for other heroes** using the borrowed skill. Turbo doubles those amounts. The mine's world hover shows the actual income.
- **Flak Cannon** has **2,500 range** across tiers. Rank 9 and the Holy variant add **100% of the builder's average base weapon damage** and inherit the attack type captured when construction starts.
- The **Titan Enchantments** book holds Vitality, Weapon, Armor, Speed, Regeneration, Auto-upgrade, and three Titan-specific abilities. Each Titan has its own tokens, ranks, and auto-upgrade choice. Research carries over through rebuilding. Ability upgrades now happen directly in the book.
- Deal at least **5% of an eligible boss's max HP** with your hero and owned units to earn rewards. Level **50–91** grants **one Enhancement Token and one Ability Token progress** per Titan. Level **92+** grants **two of each**. Three progress points grant one Ability Token.
- **F3** selects Warchief, **F4** Glacial, and **F5** Nature. All three use **T** for Teleport.
- **Warchief** gains rank-scaled Destroyer Strike and max-HP scaling on Assassin Hit. **Glacial** has a five-rank Glacial Field that slows enemies and scales with weapon damage, plus max-HP scaling on Frost Nova and Frost Bolt.
- **Nature** has permanent Thorn Reflection. At rank 5 it returns **60% of damage taken + 5% of max HP** as pure damage on a landed attack. The max-HP term also works on fully blocked hits. Hyper Rejuvenation scales with the target's maximum HP.

## Items, creep spawns, and original-map corrections

- **Creep Souls** unlock per individual creep after **2 Classic kills or 1 Turbo kill**. Credit is personal and survives respawns. **Move here** relocates eligible dead creeps' next spawns to your current position and saves it. **Saved** reuses that spot, and **Saved (N)** counts newly unlocked creeps that are dead and ready for their first move.
- **Hunt-family items** award charges to one eligible item across the allied team per qualifying kill. The highest form wins, then the highest charge count. The award is **+1 Classic / +2 Turbo** and the existing evolution thresholds still apply.
- **Boss Hunter / The Flammard** can earn progress through at least **5% boss-HP contribution**, so a teammate can qualify without the killing blow.
- `-rite` and `-riteall` sell eligible loose healing and mana consumables at charge-adjusted shop value, and collect eligible loose gold at the normal pickup value for that mode. Proceeds go to the player who started the cleanup countdown.
- Restored Darky values for shop stock, prices and trade, loot and bounty conditions, selected ability rows, and hero-selection and learning limits. Bounties count one eligible death. Ordinary revival uses **5 seconds + actual hero level** in both modes and keeps the **20% gold loss** rule.
- Restored gold pickup amounts and ordinary stack gains for **Holy**, **Cross**, **Beyond**, and related items. Restored **Wind II / Nephthys Wing** to a **20-second cooldown, 135 mana, and a 3-second channel**, and restored the original **Chronos** values.
- Restored the original cooldowns for final **Holy Bow (113 s)**, **Talisman Spirit (250 s)**, **Kan Staff (260 s)**, **Supreme (150 s)** and **God Skill Tome Teleport (30 s)**, along with the affected item mana costs and Talisman Spirit's **100-second** summon duration.
- Restored original neutral creep placements and the original **Assassin**, **Death**, and **Flak Cannon** models, including Assassin's portrait.

## Long-match stability and testing

- Removed unused high-frequency movement polling and an idle timer. Temporary locations, groups, and revival handles are released across death XP, drops, respawns, effects, chain searches, and projectile expiry. Dark base attack orders now issue once to the relevant group.
- Type `-perf` to start optional local match diagnostics and type it again to save and stop. It saves a checkpoint every **five game minutes**.
- The separate **0.57 Lab** map includes the hero and item browser, level and gold controls, test dummies, cooldown reset controls, combat diagnostics, and faster test construction. Type `-lab help` to see the commands.
