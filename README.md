# Hero of the Empire: New Dawn

New Dawn continues Darky 0.56c as a custom map for Warcraft III: Reforged. Play the regular map or use the Lab to reproduce bugs and test heroes, items, and combat.

| Download | Use it for |
| --- | --- |
| [New Dawn 0.57b](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.57b/HOTE.New.Dawn.0.57b.w3x) | Regular matches |
| [New Dawn 0.57b Lab](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.57b/HOTE.New.Dawn.0.57b.Lab.w3x) | Controlled testing with Lab commands |

Download either map above or find both in [`maps/`](maps/) when you clone or download the repository. Put the `.w3x` in your Warcraft III `Maps/Custom` folder, usually under Documents, then host it through Custom Games. Use the same map file on all clients. [Release history](https://github.com/ConRelly/hote-new-dawn/releases) · [Changelog](CHANGELOG.md) · [Lab guide](docs/TESTING.md)

- [Report a bug or suggest a change](https://github.com/ConRelly/hote-new-dawn/issues/new/choose).
- [Ask a question or discuss an idea](https://github.com/ConRelly/hote-new-dawn/discussions).
- [Look up mechanics and reproduction cases](docs/knowledge/README.md).
- [Contribute a fix or a test](CONTRIBUTING.md). [AGENTS.md](AGENTS.md) gives AI assistants the same starting points.

The original tools and documentation in this repository use the [MIT License](LICENSE). See [credits and asset terms](CREDITS.md) for the released maps.

## Known issues

- **Classic HUD cooldown display.** The blue fill can be smaller than the skill icon. This is visual and the skill cooldown works normally.
- **Custom Compact cooldown display.** A stray blue square can occasionally appear near the upper-right corner. If it gets in the way, include your camera zoom and what was on cooldown when reporting it.
- **Heavy Weapons Specialist in Classic graphics.** The model can be invisible in Reforged's Classic graphics mode. A stock Marine fallback is planned.
