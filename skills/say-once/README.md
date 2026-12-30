# Say Once — Agent Skill

Portable skill based on the canonical Say Once book. Works with clients supporting the [Agent Skills](https://agentskills.io/) format; no runtime MCP server, external calls, or executable scripts are required by the skill.

## Install locally

From the root of a clone of [sermobile/say-once](https://github.com/sermobile/say-once):

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -R skills/say-once ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills
cp -R skills/say-once ~/.agents/skills/
```

If a skill with this name already exists, review and replace or update it deliberately instead of blindly merging files. For a single project, use its `.claude/skills/` or `.agents/skills/` directory. Reopen the client if it does not discover the skill immediately.

## Example prompts

Claude Code: `/say-once Проверь описание тикета с точки зрения исполнителя`.

Codex: `$say-once Проверь, достаточно ли информации для выполнения задачи`.

Or request the behavior naturally: “Перепиши этот отчёт для технического директора, не меняя исходные факты”.

## Scope and maintenance

- [SKILL.md](SKILL.md): workflow and five modes (review, rewrite, accept, deliver, design).
- [references/checklist.md](references/checklist.md): operational rule index.
- [references/rules.md](references/rules.md) and [references/limits.md](references/limits.md): generated canonical Russian reference texts, available offline.
- [references/examples.md](references/examples.md): illustrative applications.
- [evals/cases.json](evals/cases.json): manual model-evaluation fixtures. They are not executed by the synchronization check.

The book is canonical. For contributors, follow [AGENTS.md](../../AGENTS.md). After reviewing the operational instructions, examples, and evals against source changes, run from the repository root:

```bash
python3 scripts/sync_skill.py --mark-reviewed
python3 scripts/sync_skill.py --check
```

The first command regenerates canonical references and records the reviewed source fingerprints. The second fails if the generated references or fingerprints are stale, if the checklist differs in rule numbers, or if a rule lacks an eval fixture. It does not prove semantic equivalence or model performance. GitHub Actions runs the same check. Reinstall or update previously installed copies to obtain new versions.
