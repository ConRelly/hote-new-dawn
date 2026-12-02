# Match and economy

## Setup and startup

The setup host is the first active human in the playable roster. The panel controls Classic or Turbo, General and Boss difficulty, EZ gold, all lanes versus a single lane, team mission, and Swap Ability. On host departure before Start, authority transfers to the next eligible human. The selected settings are applied to shared simulation.

Start with `NDSetup_ChooseHost`, `NDSetup_HostLeft`, `NDSetup_Start`, and `NDLoad_Start`. The `NDLoad_` tasks apply the mode-dependent work. `YRX` initially disables the lane triggers, then `YFX` schedules `YDX` to enable the selected lanes. For a report of center-only waves and a first-boss timer stuck at zero, test both an immediate Start and a Start after holding setup open longer than 20 seconds. Record the lane selection and the first observed wave and boss countdown separately.

`QPN` sets Turbo, adds its base starting gold, and requests 200% XP. `NDTempo_Interval` divides the passed wave or scheduled boss interval by 1.5 in Turbo. Follow its callers to check a specific timer. Revival and ordinary creep respawns keep their Classic timing. Check the award path before adding a multiplier to a custom XP or item reward.

## What Hell changes

Both selectors can affect a boss. General applies first in `P5E`, then Boss. The shared encounter scripts can use either setting alongside those two startup packages.

- **General Hell** configures 300% HP for the Dark Force and Neutral Hostile, and 280% for the NPC Empire. The area-wide auras add 50% attack damage for the Dark Force, 100% for Neutral Hostile, and 100% attack speed for both. The old startup banner understates the Dark Force speed aura. The Empire supplies a +70% attack damage aura for eligible structures.
- **Boss Hell** applies research `R042` to eligible Dark Force and Neutral Hostile types. It configures +250% HP and +150% attack speed. Its upgrade list includes bosses, Satyrs and dragon or Hydra hatchlings. Check unit ownership and its upgrade list before predicting the effect.
- **Either Hell setting** also requests rank-three neutral research and activates some boss-specific Hell stats and spells. Inspect the encounter routine before combining the effects. The configured attack speed and HP bonuses describe layers of the map's rules. Actual totals depend on the unit and engine.

## Starting gold and travel

In released 0.57b, sum the General and Boss tiers above Normal and add 5,000 gold per tier. EZ also adds 20% of its own starting base per tier. `ND397RewardText` calculates the displayed amount. `ND397Boots` handles the one-time Wind Boots I award when both settings are Hard or higher.

| Settings | Classic | Turbo |
| --- | ---: | ---: |
| Normal/Normal, EZ off | 1,980 | 3,960 |
| Hard/Hard, EZ off | 11,980 | 13,960 |
| Normal/Normal, EZ on | 10,000 | 11,980 |
| Hard/Hard, EZ on | 24,000 | 26,772 |
| Hell/Hell, EZ on | 52,000 | 56,356 |

The [next previews](../BUILD.md#ez-gold-previews) include all difficulty gold in the EZ selector. They award Wind Boots I only at Hell/Hell with EZ 5.

Turbo offers six free waypoints. `NDPortal_Hero`, `NDPortal_InRange`, and `NDPortal_Travel` trace the living owned hero, 350-range entry check, and destination change. Start by testing the same waypoint inside and outside range in Turbo, then verify the Classic control.

## Creep Souls, Hunt, and items

| System | Expected behavior | Source entry |
| --- | --- | --- |
| Creep Souls | One personal lineage per dynamic creep. Two Classic kills or one Turbo kill unlock it. Interleaving another player's kill preserves your progress. Only unlocked, dead, ready spawns can move. A successful Move here saves the location, and Saved counts newly unlocked dead creeps that have never been moved. | `NRSRequired`, `NRSDeath`, `NRSRespawn`, `NRSReady`, `NRSMove396`, `NRSRefresh` |
| Hunt | At most one eligible allied item gains charges per qualifying death. Highest form wins, then most charges, then player and slot. Award is +1 Classic or +2 Turbo. Player-owned summons and towers can qualify. Computer lane units cannot provide the kill credit. | `HOTEHunt_Rank` and other `HOTEHunt_` functions |
| Cleanup | `-rite` and `-riteall` settle after 20 seconds. Eligible loose healing and mana consumables use charge-adjusted sale value, and eligible loose coins use the mode-specific pickup amount. The requester receives the gold after the item is removed. | `Rite398SalePrice`, `Rite399PickupValue`, `Rite398SellGroundItem`, `Rite398Settle` |

For an economy report, compare the player's gold before and after the action and list the relevant pickup, owner, active timer, and mode. A displayed gold amount or tooltip is evidence of text. An actual payout needs the shared award path or a measurement.
