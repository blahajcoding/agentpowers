---
name: gremlin-crew
description: Run a multi-agent gremlin crew (orchestrator, research, implementation, review, QA, docs/PR writer) to build features faster and cheaper. Use whenever the user wants to implement something non-trivial across 3+ files, split work across subagents or across several coding harnesses or subscriptions, reduce token cost, or says "gremlin crew", "crew", "gremlins", "subagents", "mix and match models", "T3 Code", "parallelize this", "plan then build". Works on any harness (Claude Code, Devin, Codex, OpenCode, Antigravity, Cursor, T3 Code) by mapping roles to whatever models the user has. Skip for tiny tasks.
---

# Gremlin Crew

Strong model plans and decides. Cheap gremlins read and write. Real tests run before any LLM review.

## 0. Should you use this?

- Touches fewer than 3 files, or you already know the code: **do it yourself, stop here.**
- Otherwise continue.

## 1. Build the roster

Roles: `orchestrator`, `researcher`, `worker`, `reviewer`, `qa`, `writer` (PR + docs, optional).

Each role = **harness + model + effort**. Roles can use different harnesses and different subscriptions.

Resolve the roster in this order:
1. The user's message ("Opus for orchestration, Codex sub for review...").
2. `.crew/roster.md` in the repo (copy `roster.example.md`).
3. The harness row in `profiles.md`.
4. Ask the user once. If only one model exists, use it for every role and vary effort.

Rules:
- Reviewer should be a different model family than the worker when possible.
- **QA rule:** if a model has good computer use (can drive a browser or desktop), it does QA by actually using the app. Otherwise a cheap model writes edge-case tests and reads test output.
- Writer: a long-context, good-prose model. Never the worker.
- Prefer cheap or already-paid-for subscriptions for researcher and worker.

## 2. Cross-harness handoff

Agents on different harnesses share nothing except the repo. So the repo is the message bus.

```
.crew/            (add to .gitignore)
  roster.md       optional user config
  reports/        researcher outputs
  plan.md         chosen plan
  contract.md     interface contract
  tasks/<n>.md   one file per worker chunk
  review.md       reviewer output
  qa.md           QA output
  pr.md           PR text + docs notes
```

Each role reads only its input files and writes only its output file.

**Launching another harness:**
- If you can run it yourself (a CLI in a shell, a subagent tool), do it and wait for the output file.
- If you can't, write the task file and tell the user exactly: which harness, which model, which file to feed it. Then stop and wait.
- **T3 Code** is a control plane over harnesses the user already has (Codex, Claude Code, Cursor, Grok Build, OpenCode; check which are signed in). One thread per role, each on its own provider/model, each in its own git worktree. The user starts the thread; you supply the task file. T3 does not run models itself.
- Harnesses T3 doesn't list (e.g. Devin): the user runs that role in its own UI, same repo or branch, same `.crew/` files.

## 3. Pipeline

1. **Research (parallel, read-only).** Orchestrator lists 2-6 narrow questions. One researcher each. `prompts/researcher.md`. Max ~300 words each. Outputs to `.crew/reports/`.
2. **Verify.** Orchestrator spot-checks 1-2 `file:line` citations per report. Cheap models invent paths.
3. **Plan.** Orchestrator reads only the reports. Writes BEST and LAZIEST plans (text only), picks one. Builds both only if it truly cannot decide. `prompts/planner.md` -> `.crew/plan.md`.
4. **Split.** 2-5 chunks. One owner per file. Write the interface contract (`.crew/contract.md`) before any code.
5. **Implement (parallel).** One worker per chunk, own worktree/branch. Worker sees its task file and the contract only. `prompts/worker.md`.
6. **Merge + tests + lint + typecheck.** No LLM. Failures go back to the owning worker.
7. **Contract check.** Orchestrator confirms merged signatures match the contract.
8. **Review.** Reviewer reads the diff only. `prompts/reviewer.md`. Must-fix items go back to workers.
9. **QA.** `prompts/qa.md`.
10. **Write (optional).** Writer gets the diff, plan, and review. Produces PR description and doc updates. `prompts/writer.md`.

## 4. Cost rules

- Strong model: plan, contracts, final call. Nothing else.
- Max 2 review rounds, then orchestrator decides.
- Cap tokens and turns per worker. Worker stuck twice: escalate that chunk to the orchestrator.
- Past ~5 chunks, overhead beats savings.
- Cross-harness handoffs cost the user's attention. Don't split a role across harnesses unless it saves real money or quality.

## 5. Known failure points

- Workers drift from the contract: step 7 catches it.
- Two workers edit one file: one owner per file.
- Researcher summaries drop risks: the report format has a required "risky or surprising" field.
- Researchers disagree: orchestrator decides or asks one follow-up.
- Different harnesses see different state: always work from the same branch/worktree and read `.crew/` files, not chat history.

## 6. Tuning

`scripts/eval_researchers.py` compares researcher models on the user's repo. Use the cheapest one that passes.
