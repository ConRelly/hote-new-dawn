# Reproduction cases

These are recipes to run when a report matches the symptom. Record what happens with the exact downloaded map and the candidate. See [playtesting](../TESTING.md) for the evidence to capture.

## First wave or boss timer stalls

In Normal, host Classic with all lanes. Start once immediately and once after waiting at least 25 seconds at setup. Record the first wave in each allowed lane and whether the first boss timer progresses. Repeat the failed case in Turbo and compare Single lane as an intentional control. Trace `NDSetup_Start`, the `NDLoad_` sequence, and `YFX` / `YDX`. Escalate an unclear mission rule separately from a reproducible stalled timer.

When Start feels slow, time loading screen to setup and Start to playable separately. In 0.57b, `NDLoad_BeforeMenu` owns the pre-menu preload, including `QLE` and the ability registration reached from it. Check whether a port moved this work into the Start callback before adding any new caching.

## Excalibur appears to remove skill points

Enable Swap at a difficulty that grants a replacement and bonus. Pick Mountain King, acquire a borrowed ability, and learn several native and borrowed ranks. Record actual level, unspent points including stored overflow, and paid ranks. Change attack type with Excalibur and compare the same totals. Repeat without learned borrowed ranks and on a second form change. Trace `SP393Capture` and `SP393Finish` before changing any refund rule.

## Compact HUD loses keys or disconnects a peer

Start two clients with different HUD choices. Record whether the failure happens on initial `-hud` activation, after toggling Compact or Passives, on the first keypress, or when restoring the original UI. Try Move, Hold, a skill hotkey, learning, a targeted cast, and Escape. Repeat with peers reversing roles. Use [the multiplayer boundaries](HUD_AND_MULTIPLAYER.md) to distinguish local focus from a shared-state divergence.

## Growth or combat effect seems too strong

In Lab, use a fresh hero and record actual level, Growth Level, items, skill rank, and target armor/regeneration. Compare level 19 with 20 for the first weight change and use level 24 or 60 to cross-check the tooltip against the formula. For damage, compare isolated HP deltas on a dummy with Compact versus Full popups, and repeat in Normal with the same inputs if the result matters to ordinary play. See [progression and combat](PROGRESSION_AND_COMBAT.md).

## Mine pays an unexpected rate

On Worker, compare the same mine tier in Classic and Turbo. Read the rate and gold gained over several ticks. Repeat after an attack-type change and mine upgrade. With another living ally, switch to Team and record each eligible hero's XP before and after. Use a known personal XP modifier or remove it for the control. See [Worker and Titans](WORKER_AND_TITANS.md).

## Post-Death progression stalls (0.60b)

In a real match, record Death's arrival and defeat. A successful early kill advances to Michael after 50 seconds; if Death remains alive, Michael arrives after 10 minutes from Death's spawn. A kill close to the existing deadline must not extend it. Repeat for Laika, Psychic Sheep and Gold Bahamut, and check that older overlapping bosses cannot start a second successor. The ND060LaneTick / AP143LiveSpawn path is authoritative; Lab practice or raw-ID summons are not the live route. Compare Abyss with ordinary mode for the five Final Bosses. Submit your replay or match-time screenshot if it stalls.

## Reforged 0.61 historical checks (recheck on 0.61b)

Use the matching public Normal map. Select a non-default Move kills value, then verify unlock progress and both move actions with ordinary deaths. For Quick Cast, compare the same targeted item from Equipment and Belt, normal targeting, cancellation and ownership. To verify the Enchant menu, try `-ench` in both HUDs; use a valid Growth copy and check that insufficient fractional credit cannot spend. For lag reporting, enable `-meter` before the scene; do not infer FPS from event counts. See [current release mechanics](CURRENT_RELEASE.md).

### 0.61 duplicate aura enchant and Rite cleanup

At high effective G, compare the wearer's white weapon basis and green bonus separately from direct STR gains. R054 private Lab confirmed the main Celestial Sword and Onyx Growth aura effects. When two Growth Celestial Swords are equipped and one is enchanted, the weaker aura can persist until re-equip. Compare both slot orders and cleanup; native public pair and multiplayer observations remain open. Stone and Granite Token stacks are deposited in two-charge units; retain odd-charge stacks if the remainder matters.
