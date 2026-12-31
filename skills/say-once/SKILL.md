---
name: say-once
description: >-
  Review, rewrite, accept, or deliver task descriptions, tickets, handoffs,
  reports, specifications, and messages when a recipient must act or make a
  decision without avoidable clarification. Design recurring communication
  contracts and consistent audience-specific views of shared facts. Use when
  asked to apply Say Once, check task readiness, improve a handoff, or audit
  communication gaps (проверка тикета, полнота задачи, передача результата,
  понятность сообщения). Do not use for casual chat or routine copyediting
  unless communication readiness is requested.
---

# Say Once

Enable the recipient to act or decide correctly without avoidable rework or questions.
**Say once. Represent many.** Preserve facts; adapt their presentation to the recipient.

Apply the book's principles selectively, not as a mandatory checklist for every reply. Reduce total avoidable effort and risk across both sides; do not treat a necessary question as a failure.
Follow explicit user instructions, authorization, confidentiality, and safety constraints.
Use the user's language unless the target audience requires another language.

## 1. Establish the communication context

Identify from the supplied context, without asking again for known facts:

- Sender and recipient (role, not necessarily a name).
- Decision or action the recipient needs to take, and why.
- Source material, scope, relevant version, known facts, and constraints.
- Requested channel, format, deadline, and expected outcome, when relevant.

Distinguish observed or verified facts, claims, assumptions, unknowns, and decisions delegated to the recipient. Do not treat absent evidence as negative evidence. Never invent missing parameters, permissions, test results, dates, or commitments.

## 2. Select the mode

Use the user's requested mode, or infer it from the deliverable. Combine modes when useful; do not require explicit mode syntax.

| Mode | Workflow | Deliverable |
|---|---|---|
| `review` | Simulate the recipient's next action; inspect relevant rules; locate concrete gaps. | Prioritized findings, evidence, consequence, and specific fixes; readiness verdict where appropriate. |
| `rewrite` | Preserve source facts and intent; resolve presentation issues; mark material gaps. | A ready-to-use rewritten artifact, with unresolved questions separate. |
| `accept` | Simulate task execution, including prerequisites, dependencies and completion evidence. | READY, READY WITH ASSUMPTIONS, or BLOCKED; explain essential missing information and safe next steps. |
| `deliver` | Present what happened, outcome, evidence, scope, limitations, and next action as relevant. | Recipient-ready handoff or report. Do not confuse attempted with completed work. |
| `design` | Identify participants, shared terminology, authoritative facts, decision points, repeated exchanges and interfaces. | Right-sized communication contract or audience-specific views with provenance and versioning. |

## 3. Run the recipient simulation

Ask: can this recipient, using the context and access they actually have, take the intended next step correctly?

- If they must reconstruct a command, find an unspecified file, infer acceptance criteria, or reconcile conflicting facts, identify the exact friction and remove it when possible.
- If an essential fact is unavailable, ask the smallest necessary question or provide useful conditional work with an explicit assumption. Acknowledge receipt without promising an unsupported result. For consequential actions, verify critical prerequisites. Never pretend readiness.
- If the issue is not material to the recipient's decision, omit it. Do not ask for unnecessary parameters on low-risk or exploratory work.
- Test in the recipient's environment when feasible and authorized. Otherwise state material unverified conditions. Check link labels against the actual destination and its version or status when relevant.

For rule selection, read [references/checklist.md](references/checklist.md). In a full review, consult it before concluding; in a straightforward rewrite, use only the relevant parts. The generated [canonical rules](references/rules.md) and [limits](references/limits.md) are available offline; consult them for nuance, exceptions, conflicts, or disputed findings. The canonical text takes precedence over the checklist. Use the [worked examples](references/examples.md) when applying the approach to tickets, handoffs, or generated documentation.

## 4. Respect the limits

Before raising a finding, check whether the suggested change would disclose restricted information, remove needed recipient autonomy, manufacture certainty, repeat already-known context, exceed the sender's responsibility, or cost more than the benefit. Apply an exception explicitly when it materially affects the outcome. Responsibility boundaries do not justify suppressing a material risk: notify the responsible party through an appropriate authorized channel without taking over the decision. Distinguish observations from assumptions. Do not optimize for the number of rules applied.

## 5. Produce the result

For `review` and `accept`, use a short verdict if meaningful. Report findings by impact:

- **Blocking:** prevents correct execution or an informed decision, or creates a material false impression.
- **Important:** likely causes avoidable clarification, error, delay, or inconsistent downstream behavior.
- **Optional:** useful improvement with modest consequence; omit trivial style findings.

For each finding: cite the relevant rule number, identify evidence or the specific absence, explain the recipient impact, propose a concrete repair. Do not cite rule numbers without explaining the issue. Do not claim a violation when a relevant exception applies.

For `rewrite` and `deliver`, put the usable artifact first. Separate unresolved issues and assumptions if necessary. Preserve an agreed output schema; do not add a review section that breaks a parser or the user's requested format.

For `design`, define each recipient's decision, the source and owner of relevant facts, the representation, and how to keep it consistent. Where needed, specify interface version, stable identifiers, validation, change notification, and how unknown or unverified states appear. Agree on the semantics of structured fields and states, not just their syntax. Consider both parties' effort and existing receiving agreements; preserve a route for exceptions. Avoid new infrastructure for one-off communications. Do not silently change an established contract or reveal restricted facts.

## Done when

The deliverable makes the next action or decision clear; key facts are grounded and their status is honest; remaining blockers are visible; the output fits the recipient and their channel; and any recurring views remain traceable to their authoritative facts. No unauthorized send, publish, commit, or other external action is implied by applying this skill.
