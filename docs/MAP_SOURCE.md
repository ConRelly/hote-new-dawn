# Map source guide

Start with the archive from the report. The 0.58 Reforged Normal and Lab maps share a version. The Lab adds testing controls. **HOTE New Dawn Legacy 0.58** is the separate Frozen Throne build. Use the filename and hash to distinguish the three. [Current map hashes](../maps/README.md)

Use the [knowledge base](knowledge/README.md) for the expected behavior and exact JASS entry points for each system.

| What to inspect | Where to look |
| --- | --- |
| Runtime behavior | `war3map.j`. Trace initialization, event registration, and the full path from command or native event to gameplay state. |
| Match setup | Search `NDSetup` for the host menu and settings. Follow selected values to the wave, boss, lane, and reward startup. |
| Progression | Search `HG389` for Growth Level and actual-level handling. Trace the caller before changing an attribute, skill, or reward formula. |
| Swap Ability | Search `SWAP` and the relevant skill’s four-character raw ID. Trace eligibility, refund and learning, shared ownership, and cooldown handling. |
| Lab controls | Search `HOTELab_` in the Lab profile. Reproduce the final symptom in Normal if you suspect a gameplay defect. |
| Lycan visuals | Follow `HLyc`, `HLyH`, `HLyC`, and `HLyD` in unit data and `war3mapSkin.txt`. The unit default resolves the Dire Wolf, and the HD skin resolves to the New Dawn v4 model. |
| Units and abilities | `war3map.w3u`, `war3map.w3a`, and `Units/` data inside the archive. Search raw IDs case-sensitively. Items in these builds also use `Units/ItemData.slk` and `Units/ItemFunc.txt`. |
| Title, rules, and UI text | `war3map.w3i`, `war3map.wts`, and runtime strings in `war3map.j`. A tooltip is evidence of the displayed text. Confirm the actual effect in code and in game. |

JASS includes inherited compact code, readable New Dawn subsystems, and mixed line endings. Inspect it with a reader that preserves bytes when writing. Additions should keep the legacy boundaries intact, especially for native line comments.
