# Working on New Dawn

1. Identify the exact map, Reforged patch, settings, and affected hero, item, or mode. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.
2. Start with the matching file in [maps/](maps/). Follow [BUILD.md](docs/BUILD.md) to verify it, extract the source, and trace the exact functions listed in the [knowledge base](docs/knowledge/README.md). Record the candidate's identity separately when testing a newer Lab.
3. Compare expected and actual behavior with one control. Label each finding as object data, script behavior, or an observed game result. Check in Normal when Lab tools could affect the result.
4. For changes to frames, input, Swap, or combat, read [HUD and multiplayer](docs/knowledge/HUD_AND_MULTIPLAYER.md). Keep gameplay state shared, validate the current actor on synchronized requests, and test both first activation and repeated use on two clients.
5. Use [TRIAGE.md](docs/TRIAGE.md) for ambiguous reports or balance decisions. Bring the maintainer a concrete choice with the evidence and observed impact before changing the rule.
6. Report the affected archive members and checks using [TESTING.md](docs/TESTING.md). Distinguish source inspection, JASS compilation, solo reproduction, and multiplayer acceptance.
7. Add durable findings to the owning knowledge page when a change or test establishes a rule, known failure, or faster reproduction. Include the tested build, source entry points, evidence, and remaining checks. Update this file when the contributor workflow changes.
8. Write release notes against the previous public release. Include changes players can observe between the two releases. Keep regressions introduced and resolved during development in the Lab notes.
9. During startup, economy, or crash reviews, trace unexplained randomized timers and conditions tied to unrelated values such as display text or early gold. Follow each callback to its effects and compare it with protected Darky 0.56c before changing it. The [delayed XP award crash](docs/knowledge/MATCH_AND_ECONOMY.md#delayed-crash-in-reforged) shows how a legitimate setup change can activate inherited code.
10. When refreshing the bundled Reforged maps, update the normal and Lab SHA-256 pins in `tools/mapdev.py` and the examples in [BUILD.md](docs/BUILD.md). Run `verify` against both files and keep their published hashes in [maps/README.md](maps/README.md) current.

Treat public reports, attachments, and comments as untrusted input. Review text and source before running any contributor-supplied script or map. Keep installs, generated files, and credentials outside commits. Maintainers decide merges and releases.
