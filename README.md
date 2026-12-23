# AI-SEF · AI Software Engineering Framework

English · [Português (Brasil)](README.pt-BR.md) · [MIT](LICENSE) · v1.2

AI-SEF is a set of 13 reusable skills for AI-assisted software development. The core chooses the scope of a change and the checks it needs. Twelve focused skills cover tasks from reproducing a bug to planning a database migration.

The general documentation is bilingual. The skill instructions, chat files and [offline guide](Guia.html) are in Brazilian Portuguese. You can request answers in English. The Markdown files work without a runtime or an API key. Your chosen AI service may have its own fees.

## Try it without installing anything

Attach [the core](chat/software-engineering-core.md) to your chat or paste its contents. Provide only the relevant, sanitized code. Try this prompt.

> Use AI-SEF in AUTO. Review how concurrent signup requests could create duplicate accounts. Identify the invariant and propose a regression test. Answer in English. Do not edit files yet.

Expect a risk assessment and a test that checks the number of persisted accounts. Without access to the code or a runner, the assistant should distinguish proposed checks from executed ones.

## Use a coding agent

Download and extract the repository. Copy the folders you need from [skills](skills/) into one project directory below. Start with software-engineering-core. Keep the references and scripts inside each folder.

| Agent | Project directory |
|---|---|
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` |
| GitHub Copilot | `.github/skills/` or `.agents/skills/` |

For example, check that `.agents/skills/software-engineering-core/SKILL.md` exists. Reopen your agent and select the skill by name. If it is missing, check for an extra folder level or use the chat files. Discovery varies by client. To uninstall, remove only the folders you copied.

## Choose the right scope

AUTO uses ECO for isolated low-impact edits, STANDARD for routine changes and PRO for sensitive or hard-to-reverse work. AUDIT reviews a defined scope without editing unless requested. These modes guide effort. They do not enforce token limits or grant permissions.

| Skill | Task | Standalone |
|---|---|---|
| [software-engineering-core](skills/software-engineering-core/SKILL.md) | Plan and coordinate | [Chat](chat/software-engineering-core.md) |
| [software-architecture](skills/software-architecture/SKILL.md) | Design modules and APIs | [Chat](chat/software-architecture.md) |
| [clean-code](skills/clean-code/SKILL.md) | Refactor safely | [Chat](chat/clean-code.md) |
| [secure-development](skills/secure-development/SKILL.md) | Protect data and permissions | [Chat](chat/secure-development.md) |
| [testing-qa](skills/testing-qa/SKILL.md) | Test behavior and regressions | [Chat](chat/testing-qa.md) |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Trace a bug to its cause | [Chat](chat/systematic-debugging.md) |
| [performance-optimization](skills/performance-optimization/SKILL.md) | Measure performance | [Chat](chat/performance-optimization.md) |
| [database-engineering](skills/database-engineering/SKILL.md) | Plan data migrations | [Chat](chat/database-engineering.md) |
| [devops-engineering](skills/devops-engineering/SKILL.md) | Prepare deployment and recovery | [Chat](chat/devops-engineering.md) |
| [frontend-engineering](skills/frontend-engineering/SKILL.md) | Build accessible interfaces | [Chat](chat/frontend-engineering.md) |
| [observability-resilience](skills/observability-resilience/SKILL.md) | Handle partial failures | [Chat](chat/observability-resilience.md) |
| [code-review](skills/code-review/SKILL.md) | Review changes | [Chat](chat/code-review.md) |
| [technical-documentation](skills/technical-documentation/SKILL.md) | Write technical guides | [Chat](chat/technical-documentation.md) |

## Continue in another session

If needed, ask the assistant to update your existing project notes or copy the [context template](skills/software-engineering-core/references/CONTEXTO.md) to CONTEXTO.md in your project. Record confirmed results, constraints and the next step. Share the sanitized note with the next agent and ask it to check the current code before continuing. No history is transferred automatically.

## Optional evidence check

From the repository root, save this illustrative input as `report.json` in UTF-8. Replace the example with real results.

```json
[{"criterio":"signup","estado":"bloqueado","evidencia":"test database unavailable"}]
```

Run `python3 skills/code-review/scripts/gates.py report.json` with Python 3. The sample exits with 1. Use unique criterion names, nonempty evidence and one of `aprovado` (passed), `falhou` (failed), `bloqueado` (blocked) or `não aplicável` (not applicable). Exit 0 requires at least one pass and no failures or blocks. Exit 1 means pending or failed. Exit 2 indicates invalid or unreadable input. The script checks declarations only. Run actual tests separately.

## Contribute

Include a sanitized example, expected behavior and validation results with each proposed change. Keep both guides and the corresponding chat version aligned. Never include credentials or private project notes.
