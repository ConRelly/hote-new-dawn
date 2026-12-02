# Progression and combat

## Actual level, Growth Level, and XP

Actual level gates learning and determines the game's level display and XP requirements. Growth Level starts at 1 and adds the weight of each newly reached level. The weight is 1 through 19, then the integer decade of the destination level. At levels 20, 24, and 60, Growth Level is 21, 29, and 165.

| Question | Source entry |
| --- | --- |
| Which level does this effect use? | `HG389Weight`, `HG389Equivalent`, and `HG389UnitLevel`. Trace the effect to its actual call. |
| Why do attributes rise faster after 40? | `HG389ApplyAttributes` adds weighted hero growth, and `HG389RollAttributes` makes a separate roll of 5–20 per attribute at every new level from 41, multiplied by that level's growth weight. |
| Why did lowering and raising a Lab hero fail to grant the same permanent bonus again? | `HG389Assign` and its high-water ledger, followed by the individual passive's level-up path. A new hero is the control. |
| How does Spell Power factor into a skill? | For a traced example, `IH401SpellPower` and `SWAP43StrengthUpdate` read owned bonus + current Intelligence + four times the growth-aware level, with a zero floor. Follow the actual caster and the stage where the effect reads the value. |

The cap is 200. The XP cost levels off at 60 and XP books grant 30% of one level's XP cost from 47, reaching 525,000 base XP at 60. Verify personal XP modifiers and item rewards separately from the raw book amount.

Legacy's `-growth` report is read-only. `LGLegacyGrowth` displays actual level, Growth Level, XP, and the next level's multiplier to the requesting player. Public Legacy 0.58 disabled its registration along with `LGLegacyTestInit`. The local Legacy 0.58 Feedback r1 build registers the report separately and keeps the level setter and combat test tools inactive.

The engine kill award and the map's additional death-XP awards are separate paths. `O5B` adds the legacy companion and level-threshold rewards with 1,100-range queries. It calls `WK440UnclaimedXP` only if those branches find no recipient. That fallback checks living allied main heroes, returns if one is within 1,300, and shares custom XP through `SP371AddXP`. The fallback's 1,300 check and the original 1,100 queries serve different purposes. Use a no-companion control and log the actual killer, recipient, distances, and victim level before changing XP behavior.

## Follow the effect from source to result

For attacks, record the weapon roll, bonus attack damage, critical source, target armor and attack type, then compare observed HP lost. For spells, record the current or snapshotted stats, level input, rank, target defenses, and damage category. Use a stationary dummy with known armor and regeneration for a controlled measurement. Check the appropriate source route if the popup and HP loss differ.

| Example in 0.57 | What to trace |
| --- | --- |
| **Illidan's Demonic Reflexes** | `IH401RawCapture` captures the triggering attack before armor. `IH400Damage` / `IH400Resolve` handle the separate strike and guard. `IH400BossDeath` settles trophies. Regular attack damage, extra strike, and final HP loss are separate observations. |
| **Assassin Execute** | `SE427ExecuteMultiplier` writes the rank-dependent multiplier to the native attack effect. `SE427ExecutePassive` grants the rank-four 2% passive. Confirm the map-wide Accurate Probability setting and collect several attacks for a chance report. |
| **Specialist Unstable Projectile** | `HWSpearHitDamage` uses target armor with its Armor Shred restored, multiplied by the larger of 10 or that target's shred. Trace projectile impact and distinguish this armor-bypassing effect from a plasma basic attack. |
| **Damage text** | `CT401Hit` and `CT425Key` classify and group per target/viewer. Compact can bypass grouping for some hit categories. A grouped popup or Echo ×10 label alone cannot identify the exact HP-loss stage. |

For an ambiguous damage report, show which inputs are proven from the packed script and which depend on Warcraft behavior. A player-visible description may need a text fix while the underlying rule stays intact.

## Balance reference

For damage, recovery, or utility tuning, compare with the strongest ten or so heroes at the relevant match stage. Use the builds and synergies that make those heroes effective as references for a new skill's own role. Test healing formulas on realistic missing-HP and Spell Power values. When both terms are meant to reward the build, give each a clear contribution. Tie a proposed cap to a specific balance problem seen in play.

For an Intelligence hero, start with about 1,000 Spell Power early, 3,000–5,000 for a strong midgame build, and 5,000–20,000 late. Above 20,000 is exceptional and requires a demanding build on one of only a few heroes.

Compare damage against targets with 1 million, 10 million and 50 million HP. Use 5–10% of current HP as a reference and compare actual payoff in 15- and 30-second windows. Record interrupted combos, target health at impact, area and secondary effects. Distinguish current-HP damage from maximum-HP damage when the target is already wounded.

Ultimates can deliver roughly 3–10 times a regular skill's payoff in a comparable role. A hard-to-maximize flat hit below about 150,000 even at its ceiling is generally weak on a cooldown of 10 seconds or longer. Use these as balance references alongside how often the skill connects and what else it does.
