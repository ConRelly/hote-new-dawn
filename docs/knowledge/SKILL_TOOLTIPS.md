# Skill tooltips

Use the **learning tooltip** to tell players what changes with each rank. For a regular skill, open with a short description and give each rank one line with the changing values. Put a special rank-nine unlock on its own line. An Ultimate can keep a shorter learning description.

Use the **learned skill tooltip** for the current effect. Follow the Lycan and Specialist style with colored labels and separate lines for the effect, its conditions, and important numbers. Add a visible counter if a player needs to track progress repeatedly and the existing HUD can display it.

Give each stage of a combo its own colored heading. For effects that change on each hit, show the current rank's formula and a short example. Put important requirements and cooldowns on their own lines.

Verify the text against the ability record and its runtime handler. Check the first rank, any special rank, and both sides of a threshold that matters. Record the exact hero, actual level, Growth Level when relevant, and skill rank. Start with [source tracing](../BUILD.md#read-the-source) and the [progression and combat checks](PROGRESSION_AND_COMBAT.md).

## Reforged 0.60 and Legacy 0.58b

For current item tooltips, keep the damage type, current total, base/scaling distinction and cooldown/resource information readable. A changing value (such as Hidden Power charges or Final Artifact rolled bonuses) must read the player's actual current state; do not infer mechanics from the label. For Belt use, distinguish equipped-only stats from explicitly eligible skill interactions and actives. Keep Classic HUD and Custom Compact checks separate.

A Legacy tooltip cannot depend on Reforged-only dynamic ability or item fields. Check the actual target libraries and retained spell/effect callbacks, and document a verified static description instead of promising a native UI behavior not supported by the older client.
