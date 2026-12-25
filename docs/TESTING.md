# Playtesting

Record map filename, SHA-256 if available, client patch, Reforged Classic or HD graphics, player count, and settings. Include Classic or Turbo, both difficulties, Swap status, hero or raw ID, item build, and relevant game time.

## Lab

The public 0.60b Lab is the matching Reforged 0.60b controlled testing map. Open it in a local custom game. Earlier Lab builds are historical and must not substitute for the current matching pair. Type `-lab help` in chat for the installed command set. Useful starting points include:

- `-lab hero NAME` to find and select a hero.
- `-lab item NAME` to find or grant an item.
- `-lab level N` to set a level within 1–200.
- `-lab target 1` to spawn a target. Use `-lab refill` and `-lab reset` between measurements.
- `-lab combat` for available combat diagnostics.
- `-waves` for opening wave times and unit counts by lane after pressing Start. Check it after the first two waves if groups appear to arrive together.

Use the public Reforged map to repeat reported gameplay defects with ordinary progression. Public Normal does not include Lab benchmark or test commands; the matching Lab intentionally retains controlled testing tools. Record the exact archive and whether Lab options were active.

## Reporting lag or freezes (Reforged 0.60 and newer)

1. Type `-meter` **before** the scene where the lag tends to occur. The optional panel starts recording event counts and game-work checks from that moment.
2. Repeat the scene and take a screenshot of the panel during or just after the lag. Keep the peaks and burst values visible, and note the match time, map filename, client version, hero/items and whether other players froze too.
3. Type `-meter` again to hide the panel and stop sampling. Use `-meter 0` to `-meter 100` to change the background transparency; 100 is fully transparent. An active panel can help diagnose load, but the counters are not FPS or frame timing. The panel cannot recover history before it was enabled.
4. If the freeze happens unexpectedly before you enable the panel, provide the replay, game time and circumstances if you have them. Do not expect retrospective meter history.

The old optional performance recording command and file-export workflow have been retired for this Reforged release. The meter is not a Legacy feature. Review any replay or screenshot before attaching it to a public issue.

## Legacy training dummy

In a solo Legacy Port Test 18 match, start the match and choose a hero. Type `-dummy` or `-lab dummy` to open the settings dialog. Press a stat button to cycle HP, armor, armor type, or regeneration, then choose **Spawn / replace**. The default presets are 10 million HP, zero armor, Hero armor type, and zero regeneration. The spawn message shows the actual HP.

`-dummy stats` shows your hero's weapon hits, Execute passive crits, last damage and largest damage. Use **Refill HP and clear hit stats** to start a new sample. The dummy casts no spells and makes no attacks.

To check Assassin's passive, learn rank-four Execute and leave the active skill idle. `-execute` reports the 2% chance and current multiplier. Type `-execute test` and hit the dummy once to trigger the same damage and combat text path. `-dummy stats` should count the crit. Subsequent hits use the normal roll.

## Checks for a patch

See the [reproduction cases](knowledge/REPRODUCTION_CASES.md) for starter checks tied to the public maps.

1. Reproduce with the original map and establish the expected result. Pick a nearby control, such as another skill rank, graphics mode, host slot, or unchanged hero.
2. Use the same settings in the candidate and repeat both the reproduction and the control. Record the actual result.
3. For shared gameplay, UI-triggered actions, or Swap changes, use two Reforged clients with the same candidate. Check startup, first activation, repeated activation, and a different player’s interaction. For an ownership-sensitive change, also test a stale selection or replaced hero. Note any disconnect or state divergence.
4. State separately whether tool tests, archive readback, JASS checking, solo tests, and multiplayer tests ran. Include what remains unverified.
