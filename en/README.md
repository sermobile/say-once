# say-once · English

> Say it once. Be understood.

People have always conveyed information imprecisely — and always paid for it with re-asking, redoing, lost time. We've grown used to it and call it normal.

Today, tasks are increasingly performed by AI agents. They don't ask again — they just do. The cost of an imprecise formulation has sharply increased.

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
- **Human ↔ agent:** the agent won't ask again. It will do the wrong thing, and you'll learn about it from the result.

In the agent world, these rules stop being good manners — without them, the agent simply won't deliver what you need.

## Where to start

The book is layered. English translation is in progress — the cheatsheet and preface are ready; the full rules are still in Russian for now.

| You have | Go here |
|---|---|
| 2 minutes | [`cheatsheet.md`](cheatsheet.md) — all rules and limits on one page |
| 5 minutes | [`preface.md`](preface.md) — a slightly longer introduction |
| Full text | [`../ru/rules.md`](../ru/rules.md), [`../ru/limits.md`](../ru/limits.md), [`../ru/map.md`](../ru/map.md) — currently Russian only |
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
