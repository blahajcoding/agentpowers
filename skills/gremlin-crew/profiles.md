# Model profiles

Edit freely. Model names are starting guesses, not verified. Test with `scripts/eval_researchers.py`.

| Harness | Orchestrator | Researcher | Worker | Reviewer | QA |
|---|---|---|---|---|---|
| Claude Code | Opus 5.5 | Haiku 5.5 | Sonnet 5.5 | fresh-context Opus 5.5 (or GPT-6.2 Sol if available) | Sonnet 5.5 + Claude in Chrome (computer use) |
| Devin | Opus 5.5 | Gemini 4 Hydrogen (Low/Med) | SWE-2.1 | GPT-6.2 Sol | computer-use model if available, else cheap model + tests |
| Codex | GPT-6.2 Sol or Astra | Terra | Luna | different family if available | computer-use model if available, else cheap model + tests |
| OpenCode Go | Kimi K3.1 Pro | GLM-5.3 Flash | DeepSeek V4.1 Flash | strongest non-worker model | DeepSeek V4.1 Flash + tests (computer use only if a model has it) |
| Unknown / single model | same model | low effort | medium effort | high effort, fresh context | tests only |

## Notes

- Hydrogen: scores drop a lot at Low reasoning. Use Low/Med for code search, High for comparisons.
- Reviewer: prefer a different family than the worker, to avoid shared blind spots.
- QA: the computer-use rule overrides this table. Best computer-use model available does UI QA.

## Mixed setups (examples)

Roles can come from different harnesses and subscriptions. Put the real choice in `.crew/roster.md`.

| Setup | Orchestrator | Researcher | Worker | Reviewer | QA | Writer |
|---|---|---|---|---|---|---|
| Devin + ChatGPT sub | Opus 5.5 / Neon (Devin) | DeepSeek V4.1 Flash | SWE-2 Flash (Devin) | GPT-6.2 Sol (Codex sub) | computer-use model | none |
| + Antigravity | same | same | same | same | same | Gemini 4 Neon (Antigravity) |

## T3 Code

- Control plane over harnesses you already have. It does not include models or credits.
- Per its README: Codex, Claude Code, Cursor, Grok Build, OpenCode. One site lists Antigravity too, so check your install.
- Devin was not in any T3 provider list I found. Run Devin roles in Devin, hand off through the repo and `.crew/`.
- Use one thread per role, each in its own worktree.
