# Triage and maintainer decisions

| Finding | Next action |
| --- | --- |
| Confirmed regression or clear violation of a documented rule | Record the reproduction and control, apply `confirmed`, and propose a focused fix with a regression check. |
| Insufficient evidence | Apply `needs-reproduction`. Ask for the smallest missing detail, such as the client patch, match settings, replay timestamp, or steps. Keep any source-only findings labelled as such. |
| Behavior is reproducible but the intended rule is unclear | Apply `needs-maintainer-decision`. Bring ConRelly the issue link, the observed result, the affected versions and modes, and the smallest concrete choice. Wait for direction on the rule while continuing independent checks. |
| Suggestion or balance request | Describe the player problem, proposed outcome, likely gameplay effects, and a testable example. Bring it to the maintainer before implementing it. |
| Question | Answer from the current changelog, script, or observed behavior. Point to a specific source or command. Move open-ended discussion to GitHub Discussions. |

For each report, use a short update with the build tested, result and evidence, and proposed next action. Private coordination and public replies are separate. Contributors and AI assistants should leave release, merge, and design choices with the maintainer.
