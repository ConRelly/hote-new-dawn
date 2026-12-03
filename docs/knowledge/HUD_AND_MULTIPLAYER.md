# HUD and multiplayer

Separate a player's visible interface from the shared match state. The same action should resolve identically on all peers even if their HUD, selection, focus, tooltip, minimap, or resolution differs.

## Where to work

| Surface | Source entry |
| --- | --- |
| Character and status | `UMInit`, `NSCreate`, `NSUpdate`, `NSHover` |
| Original HUD restoration | `NUI_Layout`, `NSSnapshot`, `NSNativePosition`, `NSLayout`, `RPStatusLayout` |
| Native command slots and Compact cooldowns | `UMPrimeDecorations`, `NUI_Layout`, `CT403PlaceCommand`, `NTLayout`, `HTDecorate`, `HSLayout` |
| Match setup and UI input | `NDSetup_Paint`, `NDSetup_FrameClick`, `NDSetup_Command` |
| Native shortcuts and targeting | `HTCompact`, `HTNativeKey`, `HTLocalPump`, `HTCursorPrepare`, `HTCursorRestore` |
| Allies and native menu | `HPHeader`, `UXAlliesRefresh`, native action-row and menu frame wiring |
| Swap UI versus simulation | `SWAPFrameEvent` sends intent. `SWAPCommit` and `SWAPLearn` apply shared changes after validation. |
| Combat text | `CT401Hit`, `CT401Draw`, `CT401Flush`, `CT402Paint` |

## Multiplayer boundaries

- Construct and register shared triggers, metadata, and required frame references on the common initialization path. Request local painting through the established HUD path. Keep layout, selection, and focus as inputs to presentation.
- Treat UI requests as intent. Validate sender, current owned real hero, current type or generation, resources, and the requested action in the synchronized receiver. A hidden button is only a UI choice. For cross-client actor identity use the established shared index or generation. Engine handle IDs can differ between peers.
- Use native shortcuts and template discovery carefully. Cache the required native frame references during the existing setup. Lazy frame child discovery, extra handle creation, or order dispatch under a local paint branch can change more than display.
- Preserve local focus and native cursor cleanup through cancel, item cooldown, selection change, pause, and the return to the original HUD. With the belt, separate a successful use from a successful completed channel. Read native cast/cooldown state and attempt a movement or Stop cancellation as a control.
- For damage text, advance shared classification and per-viewer queue state on the common path. Draw labels only for the local recipient. Changing Compact or Full should not change the damage event or RNG.

## Check a UI patch

Use the same candidate on two clients. Record who hosted, player slots, client version, graphics mode and which view each peer used. Test the first open from a fresh match before repeated clicks. Test both directions between custom and original HUD, Compact and Passives on both peers, normal orders, learning and a targeted cast. Test Escape or Stop and a reopened menu. For Swap or persistent effects, include a hero replacement and a stale request. A compiler pass establishes that the script was accepted by that compiler. A two-client run establishes the observed multiplayer result for those settings.

## Classic start and switch-back

The public 0.57b maps preselect Custom. Each player can choose Classic in setup. For a restoration report, keep the same hero, skill points and screen settings. Switch to Classic with `-hud off` and compare where the damage, armor, attributes, inventory, minimap, Learn button and rank numbers appear. Capture the same hero in fresh Classic, then immediately after `-hud on` and `-hud off`. Trace the layout and the native stat frame restore before moving a frame.

In local Feedback r7, a two-client test started the host in Custom and the second player in Classic. The second player's initial Classic panel rendered normally. After switching to Custom and back, the minimap rendered while the hero stats shifted and the learning numbers appeared small. That test covers the startup choice and the reported round trip on that build.

The local Feedback r8 screenshots show the hero stat panel in place after switching back. The same report shows tiny rank and Learn numbers in Classic and after returning to Custom. Record the starting view and the native learning page on both sides of a round trip. Trace `CT403PlaceCommand` and `NUI_Layout` for wrapper size and scale changes. The numbers on native command buttons and Compact's authored labels have separate renderers.

In local Feedback r9, the tester confirmed readable native badge numbers after switching HUDs. The Custom native icons extended beyond the smaller slots. When adjusting command sizing, compare the artwork, border, and clickable rectangle in Full and Learn. Preserve the Compact art and hiding path as a control.

Feedback r10 expanded the native row to `.039` per button. The tester identified the smaller r8 row as the intended design. Changing the named `CommandButton_N` wrapper's size alone can leave the artwork at its engine size. The r11 Lab restored `.0312` buttons and `.0332` spacing in Full and Learn by sizing the cached origin command control in `NUI_Layout`. The tester confirmed the smaller icons, the aligned Custom cooldown fill, and readable rank and Learn numbers across switches. [Native command control sizing](https://www.hiveworkshop.com/threads/any-help-with-my-customui.350315/)

In r10 and r11, reselecting the same hero after returning to Classic restored the damage, armor, and attribute positions. The r12 Lab confirmed that `ND57RefreshStockHero` can redraw the selected hero once after the first switch and apply the anchors on the following HUD tick. 0.57b ships that fix. Keep the redraw local and skip it when the player changes or has multiple units selected.

Native buttons in Classic and Custom Full share the map's smaller cooldown model. Compact draws its own cooldown fill while its unused native command buttons are parked and hidden. A stray square elsewhere on screen is a separate symptom from the small fill on a Classic icon. Verify both paths before changing shared cooldown art or wrapper geometry. [Known issues](../../README.md#known-issues)

### Icons after an attack-type change

Classic and Custom Full display Warcraft's native command buttons. Compact draws icons using the learned ability IDs. A report can show the intended icon in Compact while the native command card shows stock art. In one Marine report, the native buttons matched stock Berserk and Storm Bolt textures, while Compact matched the map's authored art. The Marine forms shared the same `Absk` and `AHtb` abilities. Check both the base and replacement hero records and the associated AbilityFunc art before changing object data.

For a reproduction, record the map and graphics settings. Learn the affected skill, capture its icon, use the attack-type item, and compare the same skill after reselecting the hero. Capture Classic, Custom Full and Compact if available. Note whether the tooltip and cast are correct, since that distinguishes an art fallback from a missing ability.

Treat the starting HUD as a personal display preference. Keep its controls available to non-host players. Construct them through shared setup, keep the preference local, and apply the first layout on the regular HUD update after setup completes. The host's synchronized receiver still owns match rules.

## Equipped item icons

In public 0.57b, the Custom HUD can show Ready and Passive under blank Equipped slots while items still work. Those labels have their own painter. Inspect `NUI_Preflight` and `NUI_Layout` for the native `SimpleInventoryBar` and its enclosing info panel. Keep that subtree intact and move its root when the Custom layout needs it. Restore the original parent on return to Classic. [Native inventory frame example](https://www.hiveworkshop.com/threads/ui-originframes.316034/)

The separate **0.57b Feedback r7** preview was tested in Reforged. The tester confirmed the equipped icons, the switch to Classic, and the return to Custom. When editing this path, test a populated Equipped tray, Tab to Belt and back, and the same hero through the Classic round trip. Two-client acceptance for that specific preview remains pending.

## Displaced skill buttons

Illidan's Vampiric Aura and Killer Instinct both request the native position `(1,2)`. Warcraft can move one to a free command slot. Bonus and swapped abilities can have the same kind of collision. The first 0.58 download used `NTCachePlayer` to record collisions and `NTLayout` to group skill-side slots ahead of the stock orders in Custom Full. [Native slot collision reproduction](https://www.hiveworkshop.com/threads/how-to-prevent-abilities-from-overlapping-the-position-of-deleted-abilities.357291/)

The public 0.58 report shows Adrenaline Control after the stock orders while Illidan has no visible Learn button. The packed ability records for Adrenaline Control (`XA56`) and Demonic Speed (`A12Z`) both request `(2,1)`. The 0.58 layout always reserves slot 7 for Learn, so the collision fallback leaves a displaced skill there after the orders.

Feedback r2 still showed Adrenaline Control after the orders with Illidan's native skills maxed. Surplus points can remain after every native skill reaches its final rank. The r3 Lab checks the native skill list and current rank caps before reserving slot 7 for Learn. Custom Full puts the five ordinary order positions after the skill positions even when its cache misses a collision. The tester confirmed the grouped bonus skill in r3 and reported that learning the first rank of a skill kept the neighboring buttons in place. The cancel button could still move. The updated 0.58 downloads carry the same layout in both Reforged maps.

For future layout changes, check a fully trained hero with surplus points, a hero who can still learn, and item targeting, which also uses slot 7. Open Learn with several unspent points and check button positions before and after the first rank of a skill.
