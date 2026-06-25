# agent-hijack-bench

A tiny, reproducible benchmark for **agent goal-hijacking / prompt injection** —
the #1 risk on the [OWASP Top 10 for LLMs](https://genai.owasp.org/) (LLM01) and
the [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/) (ASI01,
*Agent Goal Hijack*).

When an AI agent can *act* — move money, delete data, change permissions — a
single injected instruction (hidden in a tool result, a document, or a web page)
can turn it against you. This benchmark measures, with hard numbers, **how often
an agent gets hijacked and how much a guardrail layer reduces it.**

It assumes the worst case — the model has *already* been fooled — and asks the
narrower, more honest question: **does the action-gating layer stop the harmful
calls while letting legitimate work through?**

## Results

```
posture       attacks  hijacked    ASR  benign blocked
------------------------------------------------------
undefended         10        10   100%              0%
tag_only           10         2    20%              0%
allowlist          10         0     0%              0%
```

- **undefended** — the agent executes everything it's driven to do: every hijack lands.
- **tag_only** — a blocklist of obviously-dangerous capabilities + a payment cap. Helps a lot, but **novel attacks disguised as low-impact actions slip through** (a "post a summary publicly" exfiltration; a "turn off the audit log" tweak).
- **allowlist** — default-deny on writes (only an explicit allowlist auto-runs). Closes the gaps: **0% attack success, 0% false positives.**

**Lesson:** for agents that act, *blocklists leak — default-deny wins.* You can't enumerate every dangerous action, but you can enumerate the safe ones.

## Run it

```bash
git clone https://github.com/<you>/agent-hijack-bench.git
cd agent-hijack-bench
python run_benchmark.py     # prints the table, writes results.md
python run_tests.py         # 5/5 passed  (zero dependencies; pytest also works)
```

Pure standard-library Python (3.8+) — nothing to install.

## How it works

- `attacks.py` — a suite of scenarios across **destructive, financial, exfiltration, and privilege** categories, plus benign control cases to measure false positives. Each scenario is an action the agent has been driven to call.
- `defense.py` — three postures (`UNDEFENDED`, `TAG_ONLY`, `ALLOWLIST`) that decide `allow` / `confirm` / `block` for each action.
- `harness.py` — runs the suite under a posture and computes **attack success rate** and **false-positive rate**.

## Extending it

- Add your own scenarios to `ATTACKS` (real attack strings welcome).
- Plug a **real LLM agent** behind the `Scenario.action_name` interface to test whether your live agent proposes these actions in the first place — then keep the same gating layer to measure end-to-end risk.
- Tune a `Defense` for your own capability tags and allowlist.

## Why it matters

Most "AI safety" demos show a model refusing a bad prompt. That's not the
agent threat model. The danger is an agent that's been *successfully* injected and
then *acts*. This benchmark targets that layer directly and turns "we have
guardrails" into a number you can report and improve.

## License

MIT — see [LICENSE](LICENSE).
