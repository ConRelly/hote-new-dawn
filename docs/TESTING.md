# Playtesting

Record map filename, SHA-256 if available, client patch, Reforged Classic or HD graphics, player count, and settings. Include Classic or Turbo, both difficulties, Swap status, hero or raw ID, item build, and relevant game time.

## Lab

Open the Lab map in a local custom game. Type `-lab help` in chat for the installed command set. Useful starting points include:

- `-lab hero NAME` to find and select a hero.
- `-lab item NAME` to find or grant an item.
- `-lab level N` to set a level within 1–200.
- `-lab target 1` to spawn a target. Use `-lab refill` and `-lab reset` between measurements.
- `-lab combat` for available combat diagnostics.

Use the public Normal map to repeat reported gameplay defects with ordinary progression. In either build, `-perf` starts optional local recording and typing it again saves and stops it. Records are written to the invoking player’s local Warcraft III `CustomMapData` folder. Review any replay, log, or screenshot before attaching it to a public issue.

## Legacy training dummy

In a solo Legacy Port Test 15 match, start the match and choose a hero. Type `-dummy` or `-lab dummy` to open the settings dialog. Press a stat button to cycle HP, armor, armor type, or regeneration, then choose **Spawn / replace**. The default target has 10 million HP, zero armor, Hero armor type, and zero regeneration.

`-dummy stats` shows weapon hit count, last damage, and largest damage from your hero. For Assassin's passive, learn rank-four Execute and use ordinary attacks with the active skill idle. The largest hit helps find a candidate crit, and the red native number helps identify it. Use **Refill HP and clear hit stats** to start a new sample. The dummy casts no spells and makes no attacks. Its first native check is pending.

In the solo Test 16 diagnostic, `-execute` reports whether the passive is attached and whether it has the temporary 50% test chance. The command reports the configured ability rank. Use actual damage and the red critical number to check the proc.

## Checks for a patch

See the [reproduction cases](knowledge/REPRODUCTION_CASES.md) for starter checks tied to the public maps.

1. Reproduce with the original map and establish the expected result. Pick a nearby control, such as another skill rank, graphics mode, host slot, or unchanged hero.
2. Use the same settings in the candidate and repeat both the reproduction and the control. Record the actual result.
3. For shared gameplay, UI-triggered actions, or Swap changes, use two Reforged clients with the same candidate. Check startup, first activation, repeated activation, and a different player’s interaction. For an ownership-sensitive change, also test a stale selection or replaced hero. Note any disconnect or state divergence.
4. State separately whether tool tests, archive readback, JASS checking, solo tests, and multiplayer tests ran. Include what remains unverified.
