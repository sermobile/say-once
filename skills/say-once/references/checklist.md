# Say Once: rule selection index

Derived operational reference, not a replacement for the book. The generated [canonical rules](rules.md) and [limits](limits.md) take precedence. Do not renumber rules independently.

## Single message and consumption environment

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 1. Ready-to-use form | Can the recipient act without reconstructing the last mile (command, steps, usable result)? | Learning, delegated responsibility, unclear recipient need. |
| 2. Don't make the recipient fetch the information | Is the essential substance available where the recipient works? | Live/large/shared sources, source owner, intentional self-service; a summary plus authoritative link can be better. |
| 3. Concrete values, not just category | Are identifiers, relevant values, or error context sufficient to locate the issue? | Secrets or restricted identifiers, category alone suffices, value unknown. |
| 8. Add context | Is the purpose and enough context visible to a recipient who only sees the message? | Already shared context, noise, confidentiality. |
| 13. Test in the recipient's environment | Is the output usable with their tools, display, permissions, or parser? | Identical environments, access unavailable, testing cost disproportionate; disclose untested assumptions. |
| 15. Descriptive link text | Does a link's label identify its destination even without opening it? | Short but meaningful label; if labels unsupported, place title next to URL. |
| 17. Recipient's channel and format | Does the agreed or appropriate receiving process determine the representation? | Task dictates channel, mass product audience, recipient unavailable; make a reasonable explicit assumption when needed. |

## Task setting and acceptance

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 4. All task parameters | Are goal, essential inputs, constraints, and completion criteria available or explicitly delegated/unknown? | Delegated choice, later-known parameter, exploratory task. |
| 5. Don't confirm what you don't understand | Can the executor simulate the next steps without hidden blockers? | Low-cost reversible action, intentionally open scope, emergency. |
| 6. Time to act | Does the notification arrive with enough time for the recipient to act? | Retrospective record, sudden emergency, monitoring responsibility elsewhere. |
| 7. Ask about obstacles before launch | Are material dependencies, permissions, constraints and prerequisites known or addressed? | Internal-only action, cheap rollback, unavailable counterpart. |
| 14. Raise a foreseeable issue promptly | Is there a grounded material concern that should be surfaced before failure? | Already known, weak evidence/high false-alarm cost, irreversible past decision; address consequences instead. |
| 16. Report consumption failure to the sender | If it fails in the recipient's environment, can the sender learn what failed, under what conditions, and its impact? | Local-only issue, historical material, trivial feedback. |

## Communication systems

| Rule | Operational check | Limits / exceptions |
|---|---|---|
| 9. Shared vocabulary | Do roles agree on terms such as done, tested, approved? | One-off low-cost interaction, shared vocabulary already exists, fully structured contract. |
| 10. Protocol for repetition | Would stable states, required fields and transitions prevent recurring misunderstandings? | Rare or creative exchanges, overhead outweighs benefit. |
| 11. Format is a contract | Are existing schema, fields, semantics and dependent workflows preserved? | No contract, explicit flexibility, agreed change (18). |
| 12. Structure for unambiguity | Where ambiguity matters, are fields, types, constraints, meanings or enumerations specified? | Brainstorming, early idea discussion, trivial one-off. Structure alone does not guarantee correctness. |
| 18. Explicit contract evolution | If circumstances change, is the contract revised with agreement, versioning or a transition plan instead of silent drift? | Minor change, pre-agreed versioning, emergency with prompt notice and mitigation. |
| 19. One model, different views | Do recipients get decision-ready views of the same maintained facts? Can substantial conclusions be traced to their source and version? Are declared, verified, absent and unknown distinct? | One-off low-cost communication, independent verification needs raw source, access restrictions, incomplete source; do not fabricate or over-engineer. |

## Six cross-cutting limits

1. Confidentiality and access: provide only authorized facts; use safe identifiers when sufficient.
2. Autonomy and learning: do not remove the recipient's intended responsibility or learning process.
3. Honest unknown: a gap is preferable to invented certainty.
4. Already known context: avoid repetition that adds noise.
5. Responsibility boundary: do not intervene or commit beyond the sender's authority.
6. Proportionality: use the smallest communication effort that materially improves the decision or action.
