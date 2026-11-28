# Roster (copy to .crew/roster.md, edit, delete unused roles)

All values are examples. Fill in what you actually have.

| Role | Harness | Model | Effort | How it runs |
|---|---|---|---|---|
| orchestrator | Devin | Opus 5.5 | high | this session |
| researcher | OpenCode | DeepSeek V4.1 Flash | low | T3 thread / CLI |
| worker | Devin | SWE-2 Flash | medium | subagent |
| reviewer | Codex (ChatGPT sub) | GPT-6.2 Sol | high | T3 thread / CLI |
| qa | any with computer use | (best computer-use model) | medium | T3 thread / manual |
| writer | Antigravity | Gemini 4 Neon | medium | Antigravity |

"How it runs" values:
- `this session`: the current agent does it.
- `subagent`: spawned by the current harness.
- `T3 thread`: user starts a thread in T3 Code on that provider; agent supplies the task file.
- `CLI`: agent runs the harness's CLI itself. Put the exact command here once you've confirmed it works.
- `manual`: user runs it in that tool's own UI.
