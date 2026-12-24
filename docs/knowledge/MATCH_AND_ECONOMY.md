# Match and economy

## Setup and startup

The setup host is the first active human in the playable roster. Match Setup controls Classic or Turbo, General and Boss difficulty, Abyss, EZ gold, all lanes versus a single lane, and team mission. Reforged also offers Swap Ability. On host departure before Start, authority transfers to the next eligible human. The selected settings are applied to shared simulation.

Start with `NDSetup_ChooseHost`, `NDSetup_HostLeft`, `NDSetup_Start`, and `NDLoad_Start`. The `NDLoad_` tasks apply the mode-dependent work. `YRX` initially disables the lane triggers, then `YFX` schedules `YDX` to enable the selected lanes. For a report of center-only waves and a first-boss timer stuck at zero, test both an immediate Start and a Start after holding setup open longer than 20 seconds. Record the lane selection and the first observed wave and boss countdown separately.

`QPN` sets Turbo, adds its base starting gold, and requests 200% XP. `NDTempo_Interval` divides the passed wave or scheduled boss interval by 1.5 in Turbo. Follow its callers to check a specific timer. Revival and ordinary creep respawns keep their Classic timing. Check the award path before adding a multiplier to a custom XP or item reward.

## Delayed crash in Reforged

Two Reforged 1.36.1.21015 crash replays ended at 9:32 in Feedback r8 Lab and 24:21 in public 0.58 Lab. The dumps show the same engine instruction failing, with the same Swordsman (`h08H`) and Tome of Experience (`texp`, ability `AIem`) data in the fault context. The first crash occurred before the first lane boss was due. Compare the replay clock and the dump before attributing a crash to the wave or boss visible in a screenshot.

The matching map path starts at `N7C` and `A8C`. Their delayed callbacks, `Z0B` and `E6C`, create that specific non-hero and give it the tome. One delay is gated on the scoreboard title length and the other on early player gold. The Feedback r2 Lab removes the two delayed awards. A Reforged r2 playtest reached the Ogre Lord countdown without a crash, past both earlier failure times. The packed-script check confirms that each callback now only releases its expired timer. For further regression checks, exercise ordinary hero XP and legitimate tome use.

All four timer functions match between the protected Darky 0.56c reference and the deprotected build input labelled 0.56b. Both original scripts call `N7C` from `main`. The original scoreboard title, `Darky 0.56c`, has 11 characters, and the title check requires more than 12. New Dawn's 0.58 title has 13. The gold check reads `Player(2)` after 24 seconds and requires at least 15,000 gold. The original base grant is 1,980 gold, with another 1,980 in QuickMode. New Dawn's EZ setup can cross the threshold. Which timer fired in each crash and the original author's reason for adding them remain unknown.

The updated 0.58 downloads carry the r2 fix in Reforged Normal, Reforged Lab, and Legacy. The initial Legacy download contained the same callbacks. The crash reports and the successful r2 playtest were from Reforged.

## What Hell changes

Both selectors can affect a boss. General applies first in `P5E`, then Boss. The shared encounter scripts can use either setting alongside those two startup packages.

- **General Hell** configures 300% HP for the Dark Force and Neutral Hostile, and 280% for the NPC Empire. The area-wide auras add 50% attack damage for the Dark Force, 100% for Neutral Hostile, and 100% attack speed for both. The old startup banner understates the Dark Force speed aura. The Empire supplies a +70% attack damage aura for eligible structures.
- **Boss Hell** applies research `R042` to eligible Dark Force and Neutral Hostile types. It configures +250% HP and +150% attack speed. Its upgrade list includes bosses, Satyrs and dragon or Hydra hatchlings. Check unit ownership and its upgrade list before predicting the effect.
- **Either Hell setting** also requests rank-three neutral research and activates some boss-specific Hell stats and spells. Inspect the encounter routine before combining the effects. The configured attack speed and HP bonuses describe layers of the map's rules. Actual totals depend on the unit and engine.

## Abyss

Abyss is a host option in 0.58 and defaults to Off. It multiplies effective max HP and landed weapon damage by 2 through encounter level 90 and by 1.5 from level 91. Ordinary lane creeps, towers, and attack speed follow the selected difficulties. The extra damage is applied on hit, and the native tooltip shows the weapon stat.

`NDABInit` activates the mode after the difficulty setup. Dark Force bosses are identified by their spawn route, so the same unit type can appear in an ordinary wave without the multiplier. Hostile neutral spawns use `NDABEnter`. `NDABApplyLife` measures effective max HP after the existing scaling. `L7N` calls `NDABAttack` along its landed weapon path. Compare the same unit in the same difficulty settings with Abyss Off and On.

Laika (`h05W`, level 180) has a separate life loss at attack start. `XUX` registers `XTX` on the attacked event. The Laika branch subtracts 400 plus the target's maximum HP divided by `GN[21]`, then another 11 times the running attack counter. The difficulty values for that divisor are 6, 5, 4, and 3. Hell/Hell writes 3 in both difficulty setup paths, for one third of max HP per attack start. The direct subtraction bypasses armor and sits outside `NDABAttack`. Abyss applies its level-180 1.5× factor to her eligible weapon damage. A player reported dying after two or three attacks from roughly 80% HP with over 4,000 armor on Hell/Hell/Abyss. The individual events were unrecorded.

## Starting gold and travel

In 0.58, EZ level 0 gives 1,980 gold in Classic or 3,960 in Turbo. EZ level 1 gives 10,000 on Hell/Hell, and scales down for easier difficulty combinations. Levels 2–4 divide the remaining gap into equal steps, rounded down, and level 5 gives the former full payout. `ND397RewardText` calculates the displayed amount. `ND397Boots` awards Wind Boots I once on each player's first hero at Hell/Hell and EZ 5.

Turbo offers six free waypoints. `NDPortal_Hero`, `NDPortal_InRange`, and `NDPortal_Travel` trace the living owned hero, 350-range entry check, and destination change. Start by testing the same waypoint inside and outside range in Turbo, then verify the Classic control.

## Creep Souls, Hunt, and items

| System | Expected behavior | Source entry |
| --- | --- | --- |
| Creep Souls | One personal lineage per dynamic creep. In Reforged 0.60, the host selects 2–20 kills in steps of two for Classic pace; Turbo uses half. The default 2/1 requirement is also the fixed Reforged 0.58 rule. Kills by your own units count; another player's kills do not advance your progress, but can make a previously unlocked spawn ready for you. Only unlocked, dead, ready spawns can move. Move Here saves the location; To Saved reuses it and moves all eligible dead spawns, while its count shows newly unlocked dead creeps that have never been moved. See [current release mechanics](CURRENT_RELEASE.md#reforged-060). | `NRSRequired`, `NRSDeath`, `NRSRespawn`, `NRSReady`, `NRSMove396`, `NRSRefresh` |
| Hunt | At most one eligible allied item gains charges per qualifying death. Highest form wins, then most charges, then player and slot. Award is +1 Classic or +2 Turbo. Player-owned summons and towers can qualify. Computer lane units cannot provide the kill credit. | `HOTEHunt_Rank` and other `HOTEHunt_` functions |
| Cleanup | `-rite` and `-riteall` settle after 20 seconds. Eligible loose healing and mana consumables use charge-adjusted sale value, and eligible loose coins use the mode-specific pickup amount. The requester receives the gold after the item is removed. | `Rite398SalePrice`, `Rite399PickupValue`, `Rite398SellGroundItem`, `Rite398Settle` |

For an economy report, compare the player's gold before and after the action and list the relevant pickup, owner, active timer, and mode. A displayed gold amount or tooltip is evidence of text. An actual payout needs the shared award path or a measurement.
