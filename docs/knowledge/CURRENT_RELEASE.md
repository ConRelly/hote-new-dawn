# Current release mechanics

The current public editions are Reforged 0.60b (HD and Classic graphics) and Legacy 0.58b for older Frozen Throne clients. Reforged 0.60b Normal and matching 0.60b Lab are the same-version release pair, with distinct identities and diagnostic scopes. Use [the exact archive checksums](../../maps/README.md) before applying observations from another edition or older Lab. Lab can reproduce controlled effects quickly; verify ordinary progression and shared gameplay in Normal when setup shortcuts could affect the result.

## Reforged 0.60b hotfix

- Late lane progression uses the existing synchronized game clock as its authority. Death, Michael, Laika, Psychic Sheep and Gold Bahamut retain their original fallback and kill-shortened delays. Exact successful actor creation commits each stage; failed births retry without creating duplicate encounters or rewarding old bosses twice. Countdown UI does not control whether an encounter advances.
- Aiolos and Moran now require Abyss, as do the existing Alpha Predator, Cosmos, and live Sword Master challenge routes. Lab practice remains separate.
- A stronghold restored after Aiolos's defeat inherits the original collapse deadline. Real stronghold death and subsequent Incarnation birth are matched by exact handles, with failed birth retries.
- Both public maps passed both compiler targets and 1,043 packed-script scenario checks each. Native multiplayer acceptance remains separate; report the map filename, mode, Death's kill time and successor arrival time.

## Reforged 0.60

- Abyss retains eligibility-specific max HP and weapon damage scaling: 2x through encounter level 90, 1.5x for level 91+. The new setup tooltip explains the Growth, boss and Tombstone features. Ally Tombstones is an optional host choice in Abyss.
- Growth items are distinct item variants; effective item Growth depends on the equipped hero Growth and the individual item's paid enchant rank. Trace actual acquisition, variant, slot and exact item instance before asserting stats or eligibility.
- Enchant via Equipment or `-enchant` / `-ench`. The table's spending cap is +10. Recycle eligible unwanted Growth items through the Kodo Beast's action and explicit confirmation. Check cancellation, ownership, fractional credits and insufficient funds. Source: `SM121Chat`, `KR355Commit`.
- Final Artifact absorbs lower Sapphire forms after its final form, with separate random percentage, flat and active bonuses. The item tooltip shows rolled totals. The grinder withdraws the last 15 recorded points; restoring them reuses the recorded outcomes. Source: `FA358Absorb`, `FA358Withdraw15`.
- In Match Setup, choose Move kills in steps of two from 2 to 20 for Classic pace. Turbo uses half. Unlock each individual creep by personal kills or kills by your units; once unlocked, another player's later kill can make it available again. Move Here saves a position; To Saved reuses it. Only dead eligible creeps move, without resetting timers. Source: `NDSetup_RequestStart`, `NRSReady`, `NRSDeath`, `NRSMove396`.
- Five new Final Bosses have independent combat controllers, phases and cleanup. Some can overlap. Use original encounter progression for a boss report, not a raw-ID test spawn. Source entry: `APLiveGodPoll`.
- Use `-help` for public commands; `-meter` toggles optional visible live sampling and `-meter 0` to `-meter 100` controls background transparency. The meter can report event counts and game-work checks, not FPS or historical lag while disabled. See [Testing](../TESTING.md).

## Legacy 0.58b

Legacy is an independent compatibility lineage. It retains the prior Fate/Hidden Power progression, including Fate's successful-cast stacks, range transition and Holy Maim progression. The separate Chronos cooldown correction handles both supported forms and hero replacement; the Onyx item no longer supplies unintended inventory capacity. Trace `LGCooldownGate`, `NER`, `HPowMaim` and actual archive item fields.

Both target-library compiler checks and scoped offline behavior checks passed; native gameplay on the exact new binary and multiplayer remain separate verification steps. Do not infer Reforged-specific boss, item, UI or meter availability from Legacy having ordinary Growth Levels.

## Suggested reports

For an item bug, send the item name/rank, hero actual/Growth level, Equipped or Belt state, mode, action and expected versus actual result.
For a lag report, include exact edition, map and client version, match time, player count, screenshot with active meter if available, and whether peers froze too. See [reproduction cases](REPRODUCTION_CASES.md) and [Testing](../TESTING.md).
