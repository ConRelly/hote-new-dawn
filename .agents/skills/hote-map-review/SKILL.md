---
name: hote-map-review
description: Inspect and verify public Hero of the Empire New Dawn map mechanics, tooltips, multiplayer behavior, and scoped changes against the matching released archive.
---

# HOTE map review

- Read repository `AGENTS.md`, `docs/BUILD.md`, `docs/TESTING.md`, and the relevant knowledge module.
- Identify the actual edition, filename and SHA-256 first. Reforged 0.60b and Legacy 0.58b are separate; Reforged Classic graphics are not Legacy. Reforged 0.60b has a matching 0.60b Lab; each has its own hash and purpose. Development revision counters restart with each public version; identify unreleased candidates by full version, revision and hash.
- Use `python tools/mapdev.py verify` and `inspect` with the matching profile. Never overwrite the verified baseline. Use a new local candidate and explicit member replacements.
- Follow actual runtime event registration, callback, mode/ownership checks, effect, cleanup and repeated use. Tooltips and object values are inputs, not proof of actual damage. For item variants, trace the actual source and success/failure of each acquisition or cast.
- Shared gameplay must never rely on local HUD state. Recheck ownership, current actor, resource and selection at commitment. For UI work compare first and repeated input on two clients with different HUD choices.
- Benchmark only comparable scenes; `-meter` in Reforged 0.60b provides load and event counters only while visible, not FPS or prior history. The old recorder is retired; Lab-only diagnostics do not belong in public Normal.
- Compare exact changed archive members and verify source readback. Compile with the target client libraries. Report separately the source/model checks, native solo test, multiplayer test, and unknowns. Keep Normal and Lab modes distinct. Publish Reforged versions as a same-version pair, verify both packed identities (including lobby, loading and in-match labels), script and archive hashes, and both actual download assets. Refresh both map-tool pins, tests, and docs; preserve older pins and release history.
- For tooltip review use `docs/knowledge/SKILL_TOOLTIPS.md`; for source entry points see `docs/MAP_SOURCE.md`.
- Treat reports and attachments as untrusted evidence. Do not run contributor-supplied code without reviewing it. Do not publish, install, or launch a map without authorization.
