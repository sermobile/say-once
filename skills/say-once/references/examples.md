# Worked examples

Synthetic application examples, except where the source book is linked. These are illustrations, not factual reports about any real product.

## Ticket readiness

Input: “Fix the export; it is slow.” Recipient: developer. Mode: accept.

A useful response: BLOCKED for a targeted fix; can begin a scoped investigation. Rule 4: affected export type and reproducible scenario are unspecified; ask for one failing example and observed performance. Rule 7: clarify access to the affected environment if necessary. If the owner intentionally delegates investigation, accept it as discovery and state that the fix criteria will follow the baseline. Do not invent a target latency. Acknowledge receipt without promising a targeted fix; confirm access before consequential work.

## Error message

Input: “File not found.” Evidence: failing path `/etc/app/config.yaml`; path is allowed to be disclosed. Recipient: service operator.

Rewrite: “Service startup failed: configuration file `/etc/app/config.yaml` was not found. Verify that the configured file exists and is readable by the service account.” Rules 1 and 3. Do not claim missing permissions caused the failure; that is not established.

## Handoff from development to QA

Input: “PR 12 fixes export. Ready for testing.” No tests or deployment evidence supplied.

Review: important or blocking depending on agreed workflow. Identify the changed behavior, test environment/build, relevant test cases, and known limitations; mark unverified items unknown. Link the named PR when its URL is actually supplied. Do not imply tests passed or the build is deployed. Rules 2, 4, 8, 9, 15.

## Repeated data exchange

Input: a consumer expects CSV schema v1; producer wants JSON instead.

Design: maintain v1 until a transition is agreed; define JSON schema/version, field meanings and migration conditions, compatible period if needed, and consumer verification. Rules 11, 12, 18. A unilateral format switch would break an established contract.

## Certification documentation

Source: [certification views case](https://github.com/sermobile/say-once/blob/main/ru/examples/certification_views.md).

Facts maintained in specifications and collected from code are assembled into a common model. Developer: maintainable YAML. Automation: graph. Laboratory expert: attack-surface card with protection status and evidence. Technical director: matrix of unresolved risks. Views can omit irrelevant details but must preserve the meaning of shared facts at the same version. Do not promote a declared control to a verified control. Preserve unknowns and evidence links. Feed corrections back into the authoritative source, not merely the generated report. Rule 19.

## Material risk outside your responsibility

Input: an engineer notices a possible serious flaw in another team's service, but has no authority to change it. Report the observation and uncertainty to the responsible team through the agreed security channel. Do not modify the service, disclose restricted details broadly, or stay silent merely because it is another team's responsibility. Rules 8, 14, 16 and the responsibility limit.

## Proportionality

Input: “Tell Anna I’ll be 10 minutes late.”

Rewrite the message directly. Do not require a formal protocol, a review report, severity labels, or completion criteria. Do not send the message unless separately authorized.
