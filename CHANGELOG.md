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
