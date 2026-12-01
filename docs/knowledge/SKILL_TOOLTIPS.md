# Skill tooltips

Use the **learning tooltip** to tell players what changes with each rank. For a regular skill, open with a short description and give each rank one line with the changing values. Put a special rank-nine unlock on its own line. An Ultimate can keep a shorter learning description.

Use the **learned skill tooltip** for the current effect. Follow the Lycan and Specialist style with colored labels and separate lines for the effect, its conditions, and important numbers. Add a visible counter if a player needs to track progress repeatedly and the existing HUD can display it.

Give each stage of a combo its own colored heading. For effects that change on each hit, show the current rank's formula and a short example. Put important requirements and cooldowns on their own lines.

Verify the text against the ability record and its runtime handler. Check the first rank, any special rank, and both sides of a threshold that matters. Record the exact hero, actual level, Growth Level when relevant, and skill rank. Start with [source tracing](../BUILD.md#read-the-source) and the [progression and combat checks](PROGRESSION_AND_COMBAT.md).
