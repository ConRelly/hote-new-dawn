# New Dawn knowledge base

Current public versions are **New Dawn 0.60b Reforged** and **New Dawn Legacy 0.58b**. Older notes identify their historical reference builds explicitly; treat them as leads and confirm behavior in the actual reported version. Reforged 0.60b has a matching 0.60b Lab for controlled checks. The 0.58 Lab is a historical resource, not a substitute.

| Report or question | Start here |
| --- | --- |
| Waves, the first boss, starting gold, missions, Creep Souls, Hunt, or cleanup | [Match and economy](MATCH_AND_ECONOMY.md) |
| XP, Growth Level, stats, Spell Power, or mixed damage effects | [Progression and combat](PROGRESSION_AND_COMBAT.md) |
| Late-boss stats, Divine armor, or never-miss attacks | [Late-boss reference](LATE_BOSSES.md) |
| Swap eligibility, donor restrictions, skill points, images, or attack-type changes | [Swap and hero forms](SWAP_AND_HERO_FORMS.md) |
| HUD, belt, lost hotkeys, Compact, minimap, or desync | [HUD and multiplayer](HUD_AND_MULTIPLAYER.md) |
| Writing skill tooltips or checking a tooltip report | [Skill tooltips](SKILL_TOOLTIPS.md) |
| Mine XP, Pure Gold, Flak Cannon, or Titan tokens and research | [Worker and Titans](WORKER_AND_TITANS.md) |
| Reforged 0.60b new Growth gear, Final Artifact, meter, boss and setup changes; Legacy 0.58b scope | [Current release mechanics](CURRENT_RELEASE.md) |
| How to turn a report into a runnable check | [Reproduction cases](REPRODUCTION_CASES.md) |

## Identify the build

Use Normal to verify regular-match behavior. Reforged Classic and HD are graphics modes of the modern client. Record the lobby title and game version separately. [Current maps and SHA-256 checksums](../../maps/)

## Use the evidence

1. Read the relevant page and the [changelog](../../CHANGELOG.md) for the expected rule.
2. Extract the reported build using the [build guide](../BUILD.md). The named functions in these notes are exact identifiers from its shipped JASS. For example, run `python tools/mapdev.py trace work/normal/war3map.j HG389Equivalent SP393Finish`.
3. Treat an object field or tooltip as configuration or display evidence. Check the runtime handler and the actual in-game effect before declaring a bug. State whether a result came from source, JASS compilation, a solo test, or a multiplayer test.
4. For an unclear mechanic or balance decision, record the observation and the smallest decision needed from the maintainer. Follow [triage](../TRIAGE.md).
