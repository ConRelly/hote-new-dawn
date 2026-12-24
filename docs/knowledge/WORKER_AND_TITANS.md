# Worker and Titans

## Mines, XP, and Flak

- `WK440Tier` and the mine construction and upgrade path identify tier and owner. The builder classification follows the original build through mine upgrades. All four native Worker forms qualify for native rates.
- `WK441GoldRate` calculates gold. Pure Gold at full tier pays 250 gold/s for Worker or 125 for other heroes with the borrowed skill, doubled in Turbo. The gold resource value used for world hover should follow the same rate.
- `WK441MineXP` uses the owner's next-level XP cost, limited at level 60, and scales by tier relative to full tier. In Reforged 0.60, at full tier in Classic pace and Solo mode, the Worker base rate is next-level XP divided by 360 per second (one level's base XP requirement in 6 minutes). A borrowed mine uses next-level XP divided by 780 per second (13 minutes). In Reforged 0.58, the corresponding rates were XP/150 and XP × 0.003 per second (historical). Gold income and tier scaling were unchanged by the 0.60 XP reduction. `WK440MinePay` applies Solo or Team sharing and the relevant XP modifiers. Team grants each eligible living ally one-third before personal modifiers. `WK444MineReadout` and `WK444MineCast` are the readout and owner-validated toggle.
- `WK439SaveFlak`, `WK439AverageAttack`, and `WK439BornFlak` are the snapshot path for rank-nine and Holy Flak Cannons. The bonus uses the builder's average base weapon damage and attack type at construction start. Flak uses 2,500 range. Compare a weapon change immediately before and after starting construction.

## Titan rewards and upgrades

`WK439Record` and `WK439Death` are the contribution and death paths. When a qualifying boss dies, the required damage contribution is 5% of maximum HP, shared across the player's hero and owned units.

| Boss level | Enhancement Tokens per Titan | Ability progress per Titan |
| --- | ---: | ---: |
| 50–91 | 1 | 1 |
| 92+ | 2 | 2 |

Each of the player's three Titans has its own allocation. Three points grant an Ability Token, with excess progress carried forward. `WK439Award`, `WK439Spend`, and `WK443RefreshBook` trace allocation, stat purchases, and display. `WK446BuyAbility` handles purchases in the Enchantments book. Check a rebuilt Titan for persistent ranks and an unbuilt Titan for accrued tokens.

| Effect | Where to verify |
| --- | --- |
| **Warchief Assassin Hit** | `WK450Prepare` applies caster maximum HP at cast preparation. |
| **Glacial Frost Nova / Frost Bolt** | `WK450Prepare` for Nova. `WK439Bolt` for Bolt and the eligible boss current-HP term. For Nova compare the primary target and another target in the area. |
| **Glacial Field** | Trace `WK450Field` and the area damage/slow in the Titan pulse. Damage runs from 60% to 100% of average base weapon damage by rank. |
| **Nature Thorn Reflection** | `WK439Combat` and `WK439ResolveCombat`. At rank five a landed hit returns 60% of damage taken plus 5% of max HP. A fully blocked landed attack still contributes the max-HP term. Use a spell hit as a control. |
| **Nature Hyper Rejuvenation** | `WK443Rejuvenation` uses the target's maximum HP. Compare healing at two different target max-HP values with enough missing health. |

In Lab, expedited construction makes setup faster. Recheck reported training time, building behavior and rewards in Normal when the profile can influence the result.
