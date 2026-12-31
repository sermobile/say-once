# say-once · English

> Say it once. Be understood.

People have always conveyed information imprecisely — and always paid for it with re-asking, redoing, lost time. We've grown used to it and call it normal.

AI agents increasingly carry out tasks. An agent may ask for clarification, but it may also act on an incorrect assumption. That makes clear instructions especially useful.

This book is about the skill of delivering information so the receiver can act immediately and correctly. It doesn't matter who they are: a colleague, a user of an interface, or an agent.

## Where this applies

The rules are the same. The contexts are three:

```
                  ┌──────────────────────────┐
                  │          RULES           │
                  └─────────────┬────────────┘
                                │
       ┌────────────────────────┼────────────────────────┐
       │                        │                        │
       ▼                        ▼                        ▼

   HUMAN ↔ HUMAN            HUMAN ↔ UI              HUMAN ↔ AGENT
   ──────────────           ───────────             ───────────────
   chat, meetings,          error messages,         prompts,
   emails, tasks            forms,                  task briefs,
                            notifications           instructions,
                                                    context windows
```

The rules don't change. What changes is the **cost of breaking them**:

- **Human ↔ human:** asking again, redoing, lost time. Familiar, tolerable.
- **Human ↔ UI:** the user doesn't get it, doesn't find it, leaves. Tolerable until a competitor.
- **Human ↔ agent:** an agent may ask, stop, or proceed with an incorrect interpretation.

In the agent world, these rules stop being good manners — without them, the agent simply won't deliver what you need.

## Where to start

The English translation is in progress. The cheatsheet and preface are available in English; the reader edition, satirical edition and full rules are currently in Russian.

| You have | Go here |
|---|---|
| Quick overview | [Cheatsheet](cheatsheet.md) — rules and limits |
| 5 minutes | [`preface.md`](preface.md) — a slightly longer introduction |
| Read the book (Russian) | [Reader edition](../ru/README.md), [satirical edition](../ru/satire.md) |
| Reference (Russian) | [Full rules](../ru/rules.md), [limits](../ru/limits.md), [rule map](../ru/map.md) |
| Live cases | [`../ru/examples/`](../ru/examples/) — currently Russian only |

## Translation status

| File | Status |
|---|---|
| `README.md` | ✅ ready |
| `cheatsheet.md` | ✅ ready |
| `preface.md` | ✅ ready |
| `rules.md` | ⏳ not translated yet (see `../ru/rules.md`) |
| `limits.md` | ⏳ not translated yet |
| `map.md` | ⏳ not translated yet |
| `examples/` | ⏳ not translated yet |
| `references.md` | ⏳ not translated yet |
| `thoughts.md` | ⏳ not translated yet |

## Agent Skill

[Say Once Skill](../skills/say-once/README.md) applies the book to task reviews, rewrites, acceptance checks, handoffs, and communication contracts in Claude Code, Codex, and other compatible agents. The book remains the canonical source; the skill is maintained alongside it.

## For contributors

- [`../AGENTS.md`](../AGENTS.md) — rules and templates (currently in Russian)
- [`../WRITING_WITH_CLAUDE.md`](../WRITING_WITH_CLAUDE.md) — workflow and sample dialogue
