# Current release mechanics

The current public editions are Reforged 0.61b (HD and Classic graphics) and Legacy 0.58b for older Frozen Throne clients. Reforged 0.61b Normal and matching 0.61b Lab are the same-version release pair, with distinct identities and diagnostic scopes. Use [the exact archive checksums](../../maps/README.md) before applying observations from another edition or older Lab. Lab can reproduce controlled effects quickly; verify ordinary progression and shared gameplay in Normal when setup shortcuts could affect the result.

## Reforged 0.61b

- Stability-first changes to setup fallback identities, shared HUD triggers, deterministic Compact skill admission, dynamic item tooltip refresh, terrain warning effects and boss callback ownership. Trace `NDSetup_RequestStart`, `SWAPUI`, `WK441MineXP` and `WK441GoldRate` against the exact release. No claim that every multiplayer desync is fixed.
- Owned-unit permanent farming credit uses an 80% admission chance for eligible respawning enemies and normal lane creeps; preserve direct-kill rules, per-skill chances/caps, and separate temporary effects. Hunter awards at most one allied-team item per qualifying kill.
- Chronos retains physical item, actor, and same-owner identical nonhero unit cooldown protection. Worker native and borrowed mines receive 1.5x gold and XP in Turbo; eligible flat research caps in Abyss rise to 50.
- Both exact edition source profiles passed both compiler targets and 1,043 progression-model checks each; the maintainer accepted the Normal native smoke test. Both packed archives were read back, with Lab-only shortcuts and accelerated timings excluded from Normal. Specific solo tests do not establish multiplayer acceptance. See the [0.61b changelog](../../CHANGELOG.md).

## Reforged 0.61

- Custom Dock HUD, optional inventory hotkeys, stock NumPad and Ctrl+NumPad belt swaps; active skills take priority. Inspect visible enemy equipment/mana. Recheck differing local views in multiplayer.
- 77 Growth variants, including Celestial Sword and Eloquence of Hermes. Ten hard Blacksmith merges at 20% in Abyss. Onyx aura scaling now +0.3 percentage points/G. Celestial and Onyx main recipient delivery tested in the predecessor private Lab; duplicate enchant refresh workaround documented in the changelog.
- Harborym milestone gem drops and late Abyss Growth rolls, Santa gold in place of coal and 5x Abyss permanent attribute/HP rewards, Forge and Poison Spear improvements, Rite payouts and protected Growth/Zeral items.
- Ranked armor-floor correction activates after one-time native qualification, with binary fallback; combat checks reduce repeated work. Modeled checks and owner reports are not measured FPS or native multiplayer proof.
- Both 0.61 archives compiled for both API targets, matched every packed member to intended changes, and passed 1,043 packed-source progression scenarios each, plus public Normal command isolation. Exact public native startup and multiplayer remain unverified; R054 private native evidence is scoped to the tested mechanics. See the [changelog](../../CHANGELOG.md).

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
