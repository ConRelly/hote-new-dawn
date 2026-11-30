# New Dawn knowledge base

These notes describe the public **New Dawn 0.57** release and its matching Lab. They record expected behavior, the part of the shipped script that implements it, and checks a contributor can run from a fresh checkout.

| Report or question | Start here |
| --- | --- |
| Waves, the first boss, starting gold, missions, Creep Souls, Hunt, or cleanup | [Match and economy](MATCH_AND_ECONOMY.md) |
| XP, Growth Level, stats, Spell Power, or mixed damage effects | [Progression and combat](PROGRESSION_AND_COMBAT.md) |
| Swap eligibility, donor restrictions, skill points, images, or attack-type changes | [Swap and hero forms](SWAP_AND_HERO_FORMS.md) |
| HUD, belt, lost hotkeys, Compact, minimap, or desync | [HUD and multiplayer](HUD_AND_MULTIPLAYER.md) |
| Writing skill tooltips or checking a tooltip report | [Skill tooltips](SKILL_TOOLTIPS.md) |
| Mine XP, Pure Gold, Flak Cannon, or Titan tokens and research | [Worker and Titans](WORKER_AND_TITANS.md) |
| How to turn a report into a runnable check | [Reproduction cases](REPRODUCTION_CASES.md) |

## Identify the build

| Profile | Download | SHA-256 |
| --- | --- | --- |
| Normal | [0.57](https://github.com/ConRelly/hote-new-dawn/releases/tag/v0.57) | `0fb4978be870f72fc2e3ed676eb8a2b5d2c2f0c5bbd72dbe19e7bbea64bbea8e` |
| Lab | [0.57 Lab](https://github.com/ConRelly/hote-new-dawn/releases/tag/v0.57-lab) | `c67d7051585d369e03f6b9af88782fb789e072c3c026a407e0c2a9faad299fa5` |

Lab displays **HOTE New Dawn R454 Shared** in the game lobby. Use Normal to verify regular-match behavior. Reforged Classic and HD are graphics modes of the modern client. Record the game version separately.

## Use the evidence

1. Read the relevant page and the [changelog](../../CHANGELOG.md) for the expected rule.
2. Extract the reported build using the [build guide](../BUILD.md). The named functions in these notes are exact identifiers from its shipped JASS. For example, run `python tools/mapdev.py trace work/normal/war3map.j HG389Equivalent SP393Finish`.
3. Treat an object field or tooltip as configuration or display evidence. Check the runtime handler and the actual in-game effect before declaring a bug. State whether a result came from source, JASS compilation, a solo test, or a multiplayer test.
4. For an unclear mechanic or balance decision, record the observation and the smallest decision needed from the maintainer. Follow [triage](../TRIAGE.md).
