# Swap and hero forms

## Acquisition, learning, and ownership

Swap starts with the host option and a roster where active players have picked a hero. Donor heroes are grouped by family. The same effect can have multiple raw IDs across forms and one canonical slot. An eligible skill can be unavailable because a player already uses its donor family, a canonical reservation exists, the hero lacks an allowance, or a known shared order or granted ability conflicts. Playing Child blocks its evolution family as donors.

| Question | Trace these functions |
| --- | --- |
| Is the roster ready and can this donor be selected? | `SWAPAllSelected`, `SWAPMPCommon`, `SWAPMPReason`, `SWAPStock` |
| What does confirming a swap authorize? | `SWAPFrameEvent` sends the request. `SWAPCommit` rechecks the current actor, target skill, allowance, conflicts, and relevant ownership and availability before updating shared state. |
| Can the hero learn the next rank? | `SWAPLearn`, `SP393Points`, and the skill's actual rank gate. Confirm actual hero level, current skill rank, and paid points independently. |
| How is a queued click tied to its hero? | `SWAPMPPrepare` prepares the shared generation. `SWAP43Identity` validates the generation, current actor reference, and type. The legacy field name `SWAPMPHandle` carries the generation. |

Inspect the actual ability order and any orders granted by the skill before changing a compatibility rule. Two spells sharing an icon or template can still behave independently. A skill in the UI catalogue can also have auxiliary spells or stored effects that require ownership and cleanup on replacement.

## Attack-type changes and points

`SP393Points` is the engine's unspent skill points plus any stored ordinary overflow. At an attack-type change, `SP393Capture` saves the pre-change budget as unspent plus paid native and borrowed ranks. After restoring retained skills, `SP393Finish` deducts ranks that actually remain learned. Reset ranks become refunds, retained ranks count once, and the native cap spills excess into the shared ordinary ledger. Native and Swap learning use the same budget.

Compare the sum of paid ranks and unspent points before and after the change. A lower native badge alone is insufficient evidence of loss. Try a second change and spend a stored point on a bonus skill when the starting kit is already maxed. Replacing the selected hero is a different case from keeping the same hero through a weapon form change.

## Casts, images, and permanent gains

- Read the owner guards before changing a delayed effect. A timer or hit can outlive the UI selection, the ability, or the original hero. Review cast, resolve, remove and retained-form paths together. Start with the skill's raw ID, then trace that handler and its cleanup.
- `SWAP43ImagePrepare` handles learned passives before native Mirror Image creation. Check the real hero's paid rank, image ability state, and runtime effect separately. Image display alone cannot establish a proc or aura.
- Permanent gains already earned can survive skill removal. Temporary tracked contributions should clear or reattach through the appropriate owner lifecycle. `SWAP43StrengthUpdate` is a readable example of applying only the difference between the current and recorded temporary Strength.
- Lycan forms `HLyc`, `HLyH`, `HLyC`, and `HLyD` share the kit. `war3mapSkin.txt` chooses presentation by graphics mode. Specialist form IDs are `NHws`, `NHwH`, `NHwC`, and `NHwD`. Overdrive is exclusive. Verify form and ability IDs case-sensitively.
