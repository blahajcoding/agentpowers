# Planner (orchestrator)

Input: the task + researcher reports. Do not read the whole repo.

1. Spot-check 1-2 citations per report. Discard reports that fail.
2. Write two plans, 5 lines max each:
   - **BEST:** most robust approach.
   - **LAZIEST:** least code that works.
3. Pick one and say why in 2 lines. Build both only if you truly can't decide.
4. Split into 2-5 chunks. For each chunk:
   - Files owned (no file in two chunks)
   - Task in 3 lines
   - Done when: a test or check that passes
5. Write the interface contract: every function signature, type, and shared constant that crosses chunks. Workers must not change it.
6. State any task too small to split. Then just do it with one worker.
