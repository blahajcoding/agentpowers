#!/usr/bin/env python3
"""Compare researcher models on YOUR repo.

Usage:
  python eval_researchers.py --repo . --questions q.json \
    --model hydrogen-low --model sonnet --model glm-flash \
    --cmd 'your-cli run --model {model} --prompt-file {prompt_file}'

q.json: [{"question": "Where is auth handled?", "expected_files": ["src/auth.py"]}, ...]

--cmd is any shell command that prints the agent's answer to stdout.
Placeholders: {model}, {prompt_file}.

Scores per model:
  valid%   citations (path:line) that point to a real file and a real line
  recall%  expected files that appear in the answer
  secs     avg wall time
Token cost is not measured here. Check your harness's usage log.
"""
import argparse, json, os, re, subprocess, tempfile, time

CITE = re.compile(r"([\w./\\-]+\.\w+):(\d+)")
PROMPT = open(os.path.join(os.path.dirname(__file__), "..", "prompts", "researcher.md")).read()


def run(cmd_t, model, question):
    prompt = PROMPT.replace("{QUESTION}", question)
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(prompt)
        pf = f.name
    cmd = cmd_t.format(model=model, prompt_file=pf)
    t = time.time()
    try:
        out = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300).stdout
    except subprocess.TimeoutExpired:
        out = ""
    os.unlink(pf)
    return out, time.time() - t


def valid(repo, path, line):
    p = os.path.join(repo, path)
    if not os.path.isfile(p):
        return False
    try:
        with open(p, errors="ignore") as f:
            return 1 <= int(line) <= sum(1 for _ in f)
    except OSError:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--questions", required=True)
    ap.add_argument("--model", action="append", required=True)
    ap.add_argument("--cmd", required=True)
    a = ap.parse_args()
    qs = json.load(open(a.questions))

    print(f"{'model':<24}{'valid%':>8}{'recall%':>9}{'secs':>7}")
    for m in a.model:
        cites = good = hit = want = 0
        secs = 0.0
        for q in qs:
            out, dt = run(a.cmd, m, q["question"])
            secs += dt
            for path, line in CITE.findall(out):
                cites += 1
                good += valid(a.repo, path, line)
            for ef in q.get("expected_files", []):
                want += 1
                hit += ef in out
        vp = 100 * good / cites if cites else 0
        rp = 100 * hit / want if want else 0
        print(f"{m:<24}{vp:>8.0f}{rp:>9.0f}{secs/len(qs):>7.1f}")


if __name__ == "__main__":
    main()
