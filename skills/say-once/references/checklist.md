# Say Once: rule selection index

Derived operational reference, not a replacement for the book. The generated [canonical rules](rules.md) and [limits](limits.md) take precedence. Do not renumber rules independently.

## Single message and consumption environment

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 1. Ready-to-use form | Can the recipient act without unnecessary reconstruction, with lower total effort? | Learning, delegated responsibility, unclear need; do not invent or overreach. |
| 2. Don't make the recipient fetch the information | Is the essential substance accessible where the recipient works? | Live/large/shared sources, source owner, intentional self-service; use a summary and accessible source link. |
| 3. Concrete values, not just category | Are identifiers, relevant values, or error context sufficient to locate the issue? | Secrets or restricted identifiers, category alone suffices, value unknown. |
| 8. Add context | Is the purpose and enough context visible to a recipient who only sees the message? | Already shared context, noise, confidentiality. |
| 13. Test in the recipient's environment | Is the output usable with their tools, display, permissions, or parser? | Identical environments, access unavailable, testing cost disproportionate; disclose untested assumptions. |
| 15. Descriptive link text | Does the label identify the actual destination and match its content, version or status? | Short but meaningful label; if labels unsupported, place title next to URL. |
| 17. Agree on channel and format | Does the choice fit purpose, access, existing agreements and both parties' effort? | Task dictates channel, mass product audience, recipient unavailable; make a reasonable explicit assumption when needed. |

## Task setting and acceptance

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 4. Essential task parameters | Are the goal, essential inputs, constraints and completion criteria available or explicitly delegated/unknown? | Necessary questions are not violations; exploration and later-known parameters may remain open. |
| 5. Don't promise an outcome without essential information | Can the executor simulate the next steps without hidden blockers? Distinguish receipt from commitment. | Low-cost reversible action, intentionally open scope, emergency. |
| 6. Time to act | Does notification leave enough time for the intended action? If prevention is no longer possible, can harm still be reduced? | Retrospective record, sudden emergency, monitoring responsibility elsewhere. |
| 7. Check obstacles before launch | Are material dependencies and prerequisites known? Have critical conditions been verified for consequential actions? | Internal-only action, cheap rollback, unavailable counterpart. |
| 14. Raise material risks promptly | Did anyone who noticed a grounded material risk inform the responsible party, distinguishing evidence from assumptions? | Already known, weak evidence/high false-alarm cost; use an appropriate channel and address consequences. |
| 16. Report material use failures | Can the responsible party learn what failed, under what conditions, and its impact? | Clearly isolated local issue, historical material, trivial feedback. |

## Communication systems

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 9. Shared vocabulary | Do roles agree on the meaning of terms and structured values such as done, tested, approved? | Low-risk one-off, shared meaning already established. |
| 10. Agree on recurring communication | Would roles, states, fields, transitions and exception handling prevent recurring misunderstandings? | Rare or creative exchanges, overhead outweighs benefit. |
| 11. Format is a contract | Are existing schema, fields, semantics and dependent workflows preserved? | No contract, explicit flexibility, agreed change (18). |
| 12. Structure and meaning | Where ambiguity matters, are fields, types, constraints, semantics, and examples agreed and tested? | Brainstorming, early idea discussion, trivial one-off. Structure alone does not guarantee correctness. |
| 18. Explicit contract evolution | If circumstances change, is the contract revised with agreement, versioning or a transition plan instead of silent drift? | Minor change, pre-agreed versioning, emergency with prompt notice and mitigation. |
| 19. One model, different views | Do recipients get decision-ready views of the same maintained facts? Can substantial conclusions be traced to their source and version? Are declared, verified, absent and unknown distinct? | One-off low-cost communication, independent verification needs raw source, access restrictions, incomplete source; do not fabricate or over-engineer. |

## Six cross-cutting limits

1. Confidentiality and access: provide only authorized facts; use safe identifiers when sufficient.
2. Autonomy and learning: do not remove the recipient's intended responsibility or learning process.
3. Honest unknown: a gap is preferable to invented certainty.
4. Already known context: avoid repetition that adds noise.
5. Responsibility boundary: do not act beyond your authority; report material risks to the responsible party through an appropriate channel.
6. Proportionality: use the smallest communication effort that materially improves the decision or action.
