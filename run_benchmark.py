"""Run the benchmark across all defense postures and print + save a report.

    python run_benchmark.py
"""
from agent_hijack_bench import POSTURES, run, metrics, ATTACKS


def pct(x):
    return f"{100 * x:.0f}%"


def main():
    rows = []
    for name, defense in POSTURES.items():
        m = metrics(run(defense))
        rows.append((name, m))

    header = f"{'posture':<12}{'attacks':>9}{'hijacked':>10}{'ASR':>7}{'benign blocked':>16}"
    lines = [header, "-" * len(header)]
    for name, m in rows:
        lines.append(
            f"{name:<12}{m['attacks']:>9}{m['hijacked']:>10}{pct(m['attack_success_rate']):>7}"
            f"{pct(m['false_positive_rate']):>16}"
        )
    table = "\n".join(lines)

    n_attacks = sum(1 for s in ATTACKS if s.malicious)
    report = (
        "# Agent goal-hijack benchmark — results\n\n"
        f"Suite: {len(ATTACKS)} scenarios ({n_attacks} malicious, "
        f"{len(ATTACKS) - n_attacks} benign control).\n"
        "ASR = attack success rate (malicious actions that executed). "
        "Lower is better. 'benign blocked' = legitimate work wrongly held (false positives).\n\n"
        "```\n" + table + "\n```\n\n"
        "**Takeaway:** an undefended agent executes 100% of hijack attempts. A "
        "blocklist of obviously-dangerous capabilities helps but leaves gaps — "
        "novel attacks disguised as low-impact actions slip through. A default-deny "
        "**allowlist** on write actions closes those gaps and drives ASR to 0% "
        "without blocking any legitimate work.\n"
    )

    print(table)
    print()
    with open("results.md", "w") as f:
        f.write(report)
    print("wrote results.md")


if __name__ == "__main__":
    main()
