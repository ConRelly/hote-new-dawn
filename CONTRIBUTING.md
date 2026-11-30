# Contributing

Pick up a [tracked issue](https://github.com/ConRelly/hote-new-dawn/issues) or start a [discussion](https://github.com/ConRelly/hote-new-dawn/discussions) for a broad idea. Small, reproducible fixes and tests are welcome from human and AI-assisted contributors.

1. Name the issue and establish the expected behavior. For balance changes, unintended-looking behavior, or changes to established mechanics, ask the maintainer for direction and share what you found.
2. Fork this repo and use the relevant map in [maps/](maps/) or from the [release list](https://github.com/ConRelly/hote-new-dawn/releases). Follow the [build guide](docs/BUILD.md) to get the actual JASS and object data locally.
3. Submit a small source change or an auditable patch recipe that runs against the named map. Keep the original byte encoding and line endings. Include exact inputs, the patch command, and the test steps. Use separate recipes or explicit differences if Normal and Lab need different changes.
4. Run the tool tests and the appropriate [in-game checks](docs/TESTING.md). Attach a short result for each client when multiplayer is involved.
5. Open a pull request with the issue link, observed behavior, changed archive members, and remaining uncertainty. Use a replay or a manually reviewed excerpt for evidence. Add reusable findings to the [knowledge base](docs/knowledge/README.md). Keep working archives, full extracted scripts, installed-game data, and personal information out of Git.

By submitting original code or docs for inclusion here, you offer your contribution under the [MIT License](LICENSE). Identify any reused material and its license in the pull request.
