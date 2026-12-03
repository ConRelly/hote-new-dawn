# Late-boss reference

Source review of the public New Dawn 0.58 Reforged Normal and Lab maps. The table gives configured base stats. Difficulty, scripted effects, and native combat change the results in a match.

| Boss | Level | Base HP | Armor | Signature pressure |
| --- | ---: | ---: | --- | --- |
| Hades (`u00R`) | 200 | 12M | Hero, 2,000 | 50% never-miss proc, 86% incoming spell reduction on the map's spell path, reactive Impale, and an attack-start life drain. |
| Gold Bahamut (`n03N`) | 200 | 20M | Small, 2,500 | Seven-second Spell Shield and a configured 3% chance for a 900× critical. Below 15M current HP, its attack-start script can subtract its remaining HP from the target. |
| Omega (`n039`) | 185 | 10M | Hero, 1,800 | Uses the same 50% accuracy ability as Hades, with a different ability kit and 60% spell reduction. |
| Belphegor (`n042`) | 170 | 8M | Hero, 2,200 | Armor- and damage-reducing auras and a configured 300K bolt with a 15-second hero stun. |
| Divine Dragon (`u00Y`) | 161 | 9.7M | Small, 2,500 | Inherits Small armor from its Frost Wyrm base record. Its breath critical has a never-miss flag on the proc, and it has 50% spell reduction. |
| Laika (`h05W`) | 180 | 6M | Hero, 700 | Its attack-start drain uses the target's maximum HP and the difficulty divisor, plus flat and accumulating terms. |

## What armor and accuracy change

The Divine column of `war3mapMisc.txt` applies **100% Chaos** and **5%** for Normal, Pierce, Siege, Hero, Magic and Spells. For comparison, Small armor takes **60% Chaos** and **40% Spells** at that stage. Numeric armor, scripted spell reduction and direct life writes are separate. No reviewed live late boss uses Divine. The explicit Divine records are the `e015` spell dummy and the `hL06` Lab armor target.

Hades and Omega use `A121`, an `AHbh` ability with `DataA1=50` and `DataE1=1` for chance and Never Miss. Hades's `Adtg` is True Sight. When Hades starts attacking at or below **9.9M current HP**, `IDA` subtracts **Hades's missing HP** from the target through a life write before the weapon result. Evasion still matters for the weapon hit. The attack-start drain can apply separately. Targeting Hades with a spell can draw an Impale response and, below 37% life, heal him for 1M.

## Guardian of Tides camp progression

The public Reforged 0.58 Lab script requires both Guardian of Tides (`nerw`) and Faceless One Deathbringer (`nfor`) before Byatis. The two clears can occur in either order. `ICI` writes `SG = 1` on Guardian's death. `ZVR` writes `AUV = 10` on Deathbringer's death. The later clear starts `ATV` with a 200-second base delay, subject to Turbo scaling. When that timer expires, `ZJR` checks both values and spawns Byatis at the center of `MNV`, (-9072, 4672).

| Clear | Next spawns at the Tides camp | Wait in the public script |
| --- | --- | ---: |
| Byatis (`n03C`) | Forgotten One (`nfgo`) | 80s |
| Forgotten One | Agiel (`n038`) | 80s |
| Agiel | Lord of Darkness (`n03D`) | 80s |
| Lord of Darkness | Neptune (`nmyr`) | 150s |

`VIX` sets the next stage on each death. `VJX` binds `BBV` to `VHX` to spawn the successor. These four delays are the same in Classic and Turbo. For a camp progression bug, trace the native death event, stage value and timer in that order. Spawning a boss by raw ID verifies its unit data and can miss the prerequisite state an original camp spawn uses. [Build and trace guide](../BUILD.md)

## Late stages in the Hades and Omega camps

- **Hades.** The Salamander (`nsll`) dies before `ICI` spawns the Black Knight (`n03M`) in `MZV`, centered at (1536, 3632). Black Knight's death starts a 240-second wait for Titan (`ninf`). Titan's death starts a 310-second wait for Hades. `SOA` sets each stage and starts `CEV`; `M9I` spawns the next boss.
- **Omega.** The green dragon chain progresses to Apocalypse (`ufro`) in `LAV`, centered at (-10832, -2320). The remaining encounters are Glacial Wolf (`nwwf`), Blood Elemental (`n041`) and Omega. `HLX` and `VIX` advance the three stages with a 190-second wait each via `JEV`. `V7X` spawns the next boss.

## Compare difficulty in game

`PZE` sets the Dark Force and Neutral Hostile HP handicap to 300% on General Hell. `P1E` grants those owners `R042` on Boss Hell, including +250% HP research for unit types that list it. Dark Force lane encounters with Death, Michael, Laika, Psychic Sheep and Gold Bahamut meet both conditions. Troll Mage, Vampire Lord and regular Bahamut get their owner's General Hell handicap and have no `R042` HP bonus. Boss difficulty can still change individual encounter scripts.

`NDABApplyLife` targets 1.5× effective max HP above level 90. In a paired Reforged playtest on double Hell, level-99 Guardian of Tides showed **4.62M HP with Abyss Off** and **4.84M with Abyss On**. The increase was 220K, half his 440K configured HP. Applying the intended factor to the effective 4.62M would yield 6.93M. This is a useful control for the 0.58-era scaling discrepancy. The separate 63M Laika reading with double Hell + Abyss still needs a paired check.

In the 0.58 script, `NDLoad_Task1` starts `P5E`. That trigger has two 12-second waits before it applies the selected difficulties. The rest of the staged loader advances while it sleeps, so `NDLoad_Finish` can start the Abyss rescan before the handicap and boss research take effect. This explains the base-HP increase on initially placed neutrals. A Reforged Lab that starts Abyss after `P7E` showed **6.9M** for Guardian of Tides and **567.0K** for level-27 Lock the Bandit on double Hell with Abyss On. Lock measured 283,500 with Abyss Off. In a reproduction, wait for difficulty setup to finish before reading max HP. The selection confirmation can appear earlier, alongside the starting-gold message.

For new bosses, these encounters give examples of pressure through accuracy, countercasts, timed defenses, health thresholds, and direct life loss. Test each mechanism on its own. If an effect can kill through a missed weapon hit, give players a separate cue for the effect.

Trace `IDA`, `IFA`, `ZOA`, `XTX`, `HPC`, `PZE`, `P1E` and `NDABApplyLife` in the matching map. Cross-check `war3map.w3u`, `war3mapMisc.txt`, `Units/AbilityData.slk` and `Units/UpgradeData.slk`. [Build guide](../BUILD.md) · [Map checksums](../../maps/)
