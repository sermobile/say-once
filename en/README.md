# say-once · English

> Say it once. Be understood.

People have always conveyed information imprecisely — and always paid for it with re-asking, redoing, lost time. We've grown used to it and call it normal.

AI agents increasingly carry out tasks. An agent may ask for clarification, but it may also act on an incorrect assumption. That makes clear instructions especially useful.

This book is about giving people enough information to act or decide correctly without unnecessary work. Consider both sides' effort and the cost of mistakes. It doesn't matter who they are: a colleague, a user of an interface, or an agent.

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

The same principles can help in all three contexts, but their application and the consequences of mistakes vary:

- **Human ↔ human:** avoidable questions, rework and delays; in consequential situations, harm.
- **Human ↔ UI:** the user cannot find or use information; mistakes or abandonment may follow.
- **Human ↔ agent:** an agent may ask, stop, or proceed with an incorrect interpretation.

Clear communication reduces the risk of avoidable rework. Results also depend on the agent's abilities, tools, data, and verification.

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
| Reader edition | Not translated yet ([Russian](../ru/README.md)) |
| Satirical edition | Not translated yet ([Russian](../ru/satire.md)) |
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
