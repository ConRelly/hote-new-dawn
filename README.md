# Hero of the Empire: New Dawn

**[📋 Changelog / patch notes](CHANGELOG.md)** · **[⬇️ Reforged 0.61b download](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.61b/HOTE.New.Dawn.0.61b.w3x)** · **[💬 Discussions](https://github.com/ConRelly/hote-new-dawn/discussions)** · **[🐛 Report an issue](https://github.com/ConRelly/hote-new-dawn/issues/new/choose)**

[![Support on Patreon](https://img.shields.io/badge/Support%20on%20Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white)](https://www.patreon.com/cw/conrelly)

## Downloads

New Dawn continues Darky 0.56c as a custom map for Warcraft III. Choose the Reforged map, its Lab for controlled testing, or the Legacy edition for older Frozen Throne clients.

| Download | Use it for |
| --- | --- |
| [New Dawn 0.61b](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.61b/HOTE.New.Dawn.0.61b.w3x) | Regular Warcraft III: Reforged matches (HD or Classic graphics) |
| [New Dawn 0.61b Lab](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.61b/HOTE.New.Dawn.0.61b.Lab.w3x) | Map development and testing (Lab commands, test shortcuts and accelerated setup; not regular progression) |
| [New Dawn Legacy 0.58b](https://github.com/ConRelly/hote-new-dawn/releases/download/v0.58b-legacy/HOTE.New.Dawn.Legacy.0.58b.w3x) | Separate older Frozen Throne edition, with 1.28.5 and 1.29.2-compatible script checks |

Download the edition above or find the map files and checksums in [`maps/`](maps/). Put the `.w3x` in your Warcraft III `Maps/Custom` folder, usually under Documents, then host it through Custom Games. Use the same map file and a compatible client on all peers. [Release history](https://github.com/ConRelly/hote-new-dawn/releases) · [Changelog](CHANGELOG.md) · [Testing and lag reporting guide](docs/TESTING.md)

- [Report a bug or suggest a change](https://github.com/ConRelly/hote-new-dawn/issues/new/choose).
- [Ask a question or discuss an idea](https://github.com/ConRelly/hote-new-dawn/discussions).
- [Look up mechanics and reproduction cases](docs/knowledge/README.md).
- [Contribute a fix or a test](CONTRIBUTING.md). [AGENTS.md](AGENTS.md) gives AI assistants the same starting points.

The original tools and documentation in this repository use the [MIT License](LICENSE). See [credits and asset terms](CREDITS.md) for the released maps.

## Support development

New Dawn is free to play. If you enjoy the map, optional [Patreon donations](https://www.patreon.com/cw/conrelly) help cover ongoing development costs. Thank you for playing and contributing feedback!

## Known issues

- **Classic HUD cooldown display.** The blue fill can be smaller than the skill icon. This is visual and the skill cooldown works normally.
- **Custom Compact cooldown display.** A stray blue square can occasionally appear near the upper-right corner. If it gets in the way, include your camera zoom and what was on cooldown when reporting it.

- **Duplicate Celestial Sword Growth auras.** If the weaker aura remains after enchanting one of two equipped copies, unequip and re-equip the enchanted copy.

- **Intermittent multiplayer loading/dropout and saved-game HUD restoration.** Please report the map and client version, replay and error/desync logs. The 0.61b stability changes do not establish that all multiplayer dropouts are resolved.
