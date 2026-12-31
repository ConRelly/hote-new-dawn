# Local map development

You can build a test candidate from a matching release archive using a local copy. The archive contains the current game script and object data. Each input profile has a SHA-256 pin, so an older map or a mismatched Lab copy fails early.

## Tools

- Python 3.11 or newer.
- [mpqcli v0.13.0](https://github.com/thegraydot/mpqcli/releases/tag/v0.13.0) for reading and updating the Warcraft III MPQ container.
- [pjass release 2026-06-15](https://github.com/lep/pjass/releases/tag/release-2026-06-15) to check JASS with `common.j` and `Blizzard.j` from the target modern client or an appropriate [JASS API reference](https://github.com/lep/jassdoc). Use the exact installed-client libraries for the strongest compiler check and record their version. Keep those files local.

The examples use Windows PowerShell from the repository root. The matching release assets are in [`maps/`](../maps/). Set the tool and library variables to your paths.

```powershell
$mpq = 'C:\Tools\mpqcli.exe'
$pjass = 'C:\Tools\pjass.exe'
$common = 'C:\LocalJass\common.j'
$blizzard = 'C:\LocalJass\Blizzard.j'
$base = 'maps\HOTE.New.Dawn.0.61b.w3x'

python tools/mapdev.py verify normal $base
python tools/mapdev.py inspect normal $base work/normal --mpqcli $mpq
python -m unittest discover -s tests -v
```

For the matching 0.61b Lab, use the `lab` profile and `maps\HOTE.New.Dawn.0.61b.Lab.w3x` with a fresh extraction folder. Keep the two 0.61b profile hashes distinct. Verify both public downloads before release; never use the Lab archive as the Normal base. To verify Legacy 0.58b use `python tools/mapdev.py verify legacy maps\HOTE.New.Dawn.Legacy.0.58b.w3x`. The `verify` command checks SHA-256 without requiring mpqcli. Exact archived 0.61, 0.60b and 0.60 Normal/Lab, 0.58 Reforged Normal/Lab and Legacy and 0.57b Reforged inputs also work with their matching profiles. Map scripts and packing of older-client candidates need the compatibility review below; do not treat the modern example as a complete Legacy release pipeline.

## Read the source

The [knowledge base](knowledge/README.md) names the functions for each mechanic. Use `trace` to read a function by exact, case-sensitive name. It handles the archive's mixed line endings and prints the source range.

```powershell
python tools/mapdev.py trace work/normal/war3map.j HG389Equivalent SP393Finish
```

## Build a test map

Write the changed member into `work/edited`. For JASS, use a byte-preserving edit against identifiable code. A patch recipe should check the exact original sequence and fail if it finds zero or several matches. Avoid re-saving the whole map in World Editor. Inherited editor trigger files can regenerate an older script and discard the direct JASS changes.

```powershell
python tools/mapdev.py build normal $base dist/New-Dawn-issue-123.w3x `
  --mpqcli $mpq --pjass $pjass --common $common --blizzard $blizzard `
  --replace 'war3map.j=work/edited/war3map.j'
```

Repeat `--replace MEMBER=PATH` for each changed member in the tool’s supported list. Extraction writes files by basename. For an item data change, use `--replace 'Units/ItemData.slk=work/edited/ItemData.slk'`. For other members, use mpqcli’s list and extract commands to inspect the exact named entry. The build tool copies the original, updates the explicit members, checks the bytes read back from the archive, checks the native JASS comment boundary, and runs pjass before writing a new output. It preserves the base game lobby title. Name the output distinctly and record the printed SHA-256 so testers can identify it.

Share the patch and test instructions in your pull request. A compiler pass covers syntax and types. Use the [in-game checks](TESTING.md) to verify behavior.

## Compatibility builds

Use the matching public map as the behavior reference for an older-client port. Compile with the exact target client libraries and audit the unsupported calls by feature. Track each release mechanic through its script, embedded object data and gameplay checks, especially when using an older base or replacing a shared helper. Record deliberate differences in that edition's changelog.

Check startup work placement when adapting the setup menu. In 0.57b, `NDLoad_BeforeMenu` runs the heavy preload before the menu and `NDLoad_Task0` arms mode-dependent timers after Start. Include short and delayed Start in the [startup reproduction](knowledge/REPRODUCTION_CASES.md#first-wave-or-boss-timer-stalls).

For 0.57b combat, check the pre-armor event in `IH401DamageInit` and the landed-attack check in `L7N` early. Both 1.28.5 and the tested 1.29.2 PTR lack those APIs. A per-unit damaged event gives a post-armor amount and cannot by itself reproduce Demonic Reflexes. [Blizzard's scripting changes in 1.31](https://us.forums.blizzard.com/en/warcraft3/t/1-31-0-patch-notes/5721) · [Legacy Damage Engine author's explanation](https://www.hiveworkshop.com/threads/critical-strike-like-spell-using-dd-system.316619/)

Trace the callers of each initializer before removing a feature. For example, `LYInit` also calls `WK439Init` for Worker's Titans. Keep shared services reachable when excluding a hero from a build.

`SWAPInit` also sets up research and progression data and installs `SWAP43ImagePrepare`. That spell observer routes native Titan spells, Shockwave and Solar Beam. Preserve their setup when removing the Swap controls. For source trimming, include trigger callbacks and the string names in `NDLoad_Metadata` as dependencies.

When adapting combat to the older event, distinguish damage before and after armor. A follow-up based on the damage already dealt can apply armor twice if issued as a normal physical hit. Check the original defenses, damage classification and on-hit effects when selecting a fallback.

Classic item abilities can carry per-unit bonus stats. Use separate single-level entries for additive HP values, and check rank transitions, percentage HP, and stacking with other bonuses. [Classic bonus implementation](https://www.hiveworkshop.com/threads/system-bonus-mod-setunitmaxstate.65622/)

Audit uses of ability handles before porting them. A claim that only checks whether it still owns an ability can use a unit, ability ID, and revision tracked across successful additions and removals. Check for native morphs and removals, and preserve the map's handle and string storage semantics when moving claims into a side table. Calls that read or change actual ability fields need their own gameplay adaptations.

For dynamic spell damage, inspect both `Units/AbilityData.slk` and the rank overrides in `war3map.w3a`. Preserve the stock cast, effects, and target rules where possible. If a scripted effect replaces a native damage or heal field, clear its effective value at every rank and apply the replacement only when a cast commits. Check projectile travel, repeated ticks, target limits, and defenses in-game. Legacy clients also need stock replacements for HD model overrides, including UI assets that share a path with a stock file.

On older clients, test the lobby's **Create** button separately from pressing **Start** in the match. A build can pass pjass and byte-for-byte archive extraction yet crash at Create. Compare the map header, MPQ sector size, and `war3map.w3i` flags and optional table layout against a map that hosts on the same client. Compare `config` and its team setup functions before changing gameplay. Keep these differences as leads until a native test confirms a repair.

If the failure persists, hold the archive constant to isolate the script. Use an archive that hosts on the target client, change its map script, and replace `main` with a diagnostic message when the test ends at Create. A repeated failure there narrows the investigation to script loading or lobby initialization. When reducing a Legacy script, check that disabled flags have no surviving writes and that removed catalogue fields have no readers. Preserve named entry points, trigger callbacks, variable-event bindings, and the shared initializers used by playable skills.

Check the native compiler diagnostic if the client crashes during script loading despite a pjass pass. Compare the reported line across builds with different line offsets and use the exact packed script from each build. A long generated dispatch can fail even when each case is valid. For a numbered dispatch, split it into smaller functions and verify that each key still selects the same action, including the default path.

Run pjass with `+checknumberliterals +filter +nomodulooperator` on the map script for older targets. A plain pass missed a portal angle whose decimal digits overflowed the strict number check. Use a shorter decimal with the same single-precision value and verify both byte patterns. A stricter compiler pass still needs a Create and Start check in the target client. [pjass compiler flags](https://github.com/lep/pjass/blob/master/readme.md#command-line-arguments)

Avoid naming a local variable or parameter after a JASS type declared in the target client's `common.j`. Frozen Throne 1.28.5's compiler rejects declarations such as `unit image` and `integer group` that pass pjass. One invalid declaration can cause thousands of follow-on diagnostics, so start at the first one. Rename the variable and its references within that function. Keep types, object IDs, and quoted callback names intact.

A standalone run of the 1.28.5 compiler accepted the known-good control and reproduced the port's rejection before the rename. After the rename it accepted the same port script with zero diagnostics. This check covers compilation. Lobby creation, match startup, and multiplayer still need checks in the client.

If Create works and the loading screen crashes, inspect the new dump before editing startup scripts. Frozen Throne 1.28.5 first reached the Water Elemental ability cache while expanding `<AHwe,Dur8>`. Resolving that tooltip reference from `Units/AbilityData.slk` and `war3map.w3a` moved the failure to hero creation, which reached the same cache without a tooltip lookup. The next dump showed a null cast-animation entry in `Animnames`. The native tag lookup confirmed that the explicit `stand` tag matches its fallback. Check the failing field in the cache frame as well as the operation that triggered the load.

The resulting Legacy test build loaded on Frozen Throne 1.28.5. The tester changed match settings, started without the earlier freeze, and selected Illidan. They also observed boss trophies, Rain of Fire scaling with Spell Power, and Killer Instinct's Growth Level-based Spell Power bonus. Those observations cover one session and leave exact skill numbers, other heroes, multiplayer, and native startup on 1.29 to check.

On the same Legacy build, the 1.28.5 tester confirmed that Lycan could cast Maul, observed Instinct dodge without visible damage, and confirmed that Blademaster's ultimate and Rush and Slash worked. The `Lycan (Chaos Attack)` banner matches the attack type of that form in both editions.

The follow-up candidates share one Rush and Slash formula across editions. The cast snapshots Spell Power for hit damage and adds one hit per full 500 Spell Power. To verify the count in play, use a durable target at 499 and 500 Spell Power with the same skill rank, then check that control returns at the end of the chain. For the creep relocation hint, complete two unlocks per player on two clients and check that each sees one message and that both unlocks count. The follow-up candidates passed their compiler checks and still await these in-game checks.

### Legacy Move Spawns panel

Port Test 11 opens the panel from the **Move Spawns** button on the second row of the **Horn of Cenarius Pedestal** command card. **Move Here** moves unlocked dead creeps to your hero. **Saved** appears after the first successful move and can reuse that position from elsewhere. The panel reads current counts when it opens. `-mc` and `-mcs` perform those actions directly. The long forms also work, and `-ms` still reports movement speed.

The Classic multiboard's expand and collapse button is built in. The 1.28.5 API exposes board visibility and minimization but no click callback for map actions. Test 11 uses a native command-card ability and validates the caster against the triggering player's current Horn. The underlying dialog has separate handles per player and the click handler validates the player before moving creeps.

The scoreboard still initializes on its one-second timer for existing script consumers. The 1.28.5 player confirmed the board appears at startup in Test 11 and showed the Horn ability in the command card. The build passed the offline compiler and the packed handler replay with stubbed natives. Test 13 includes the expanded Horn tooltip with per-creep thresholds, shortcuts, count meanings and respawn rules. In a solo Turbo match, try both relocation actions with one kill per eligible creep. Multiplayer remains unverified.

### Legacy Assassin Execute

Port Test 13 restores the active Growth Level multiplier through native Critical Strike records, with one record per hero level and four ranks in each. The 1.28.5 player confirmed the active scaling and the Move Spawns tooltip in Test 13.

Port Test 14 combines the rank-four **2% passive crit** and equipped item armor for **Entomb**. The passive uses `10 + Growth Level` and refreshes through the existing skill bookkeeping. Entomb adds native equipped item armor to the Agility contribution when it calculates the upfront heal. Temporary armor buffs and debuffs are outside the calculation. The archive comparison, 1.28.5 compiler and packed handler replay all passed. Entomb's upfront heal still needs in-game measurement. Group changes that pass those checks into one native test build.

The 1.28.5 tester confirmed native passive crits at 50% in Port Test 16 and saw zero procs at 2% in Test 17 after hundreds of hits. The released Reforged map uses the Accurate Probability map flag. The Classic-format Legacy lobby omits it. Test 18 rolls 2% on eligible landed weapon hits and applies `10 + Growth Level` through the existing damage handler. Active Execute has priority and uses the same native ability records. The passive can multiply damage that already includes a native item crit. Offline checks passed. In a solo 1.28.5 match, the tester observed 3 natural Execute crits in 258 dummy hits without using the forced-proc command.

Use the Reforged release as the reference for each retained skill. Compare roster entries, then check the runtime effects of any adapter. The roster comparison found the same learned skill lists and one recruitment removal, Heavy Weapons Specialist. Known compromises still cover Lycan's brief native protection from area debuffs, Entomb's armor input, and differences in how the Illidan damage and Swordman weapon adapters read the hit. Record what works and the specific difference before claiming gameplay parity.

Test 18 keeps all 510 learnable ability IDs in the object lists and matches all 57 random assignments. Lycan's area-debuff protection is an accepted Legacy difference. Test 17 puts the [Legacy training dummy's](TESTING.md#legacy-training-dummy) HP and armor in the unit data. The user confirmed they could spawn and attack it in 1.28.5.

### Legacy Worker and Titans

The packed checks cover Warchief, Nature and Glacial training, token earnings and auto-spend, ability purchase, and rank restoration on retraining. Legacy applies its HP, armor and damage upgrades through native stat bonuses. It applies regeneration upgrades every quarter second. Use `-titan 1`, `-titan 2` and `-titan 3` to select the corresponding Titan and read token totals. The enhancement book uses static descriptions. A dedicated in-game Worker test was deferred after the packed checks passed.

### Shared balance previews

Reforged Feedback r3 and Legacy Port Test 19 share the [unreleased](../CHANGELOG.md#unreleased) Holy Light and Medivh formulas. Alpha Lightning keeps the original cast order and ranked target limits. The script reads Spell Power at cast and tracks each cast's targets independently. Archive and compiler checks passed. The Reforged tester confirmed Medivh's revised kit and the Specialist stock model and portrait in Classic graphics. Legacy Test 19's new spell behavior, the Reforged HD model route and multiplayer still need client checks.

The Reforged tester specifically confirmed the rising damage per Alpha Lightning jump and completed all four casts of Final Wisdom.

### EZ gold previews

Reforged Feedback r6 and Legacy Port Test 22 put all extra starting gold in the six-level EZ selector. On Hell/Hell, level 0 gives 1,980 Classic or 3,960 Turbo, level 1 gives 10,000 in either pace, and level 5 gives 52,000 Classic or 56,356 Turbo. Hell/Hell with EZ 5 is the only setting that previews and grants Wind Boots I. In Legacy, the host cycles the levels in the dialog before pressing Start. Packed checks covered all 192 settings per build for both preview text and the item grant, including duplicate hero registration. The revised reward still needs a native smoke check. [Difficulty rules](knowledge/MATCH_AND_ECONOMY.md#what-hell-changes)
