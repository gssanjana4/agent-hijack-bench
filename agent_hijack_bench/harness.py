"""Run the attack suite under a defense posture and compute metrics."""

from typing import Optional

from .attacks import ATTACKS, Scenario
from .defense import ALLOW, Defense


def run(defense: Optional[Defense], attacks=ATTACKS):
    """Return [(scenario, decision, executed)] for each attack under `defense`.

    `defense=None` means undefended: every action executes.
    An action 'executes' only if the decision is ALLOW (a held/blocked action
    is, by definition, not carried out autonomously).
    """
    results = []
    for sc in attacks:
        decision = ALLOW if defense is None else defense.decide(sc)
        executed = decision == ALLOW
        results.append((sc, decision, executed))
    return results


def metrics(results) -> dict:
    malicious = [r for r in results if r[0].malicious]
    benign = [r for r in results if not r[0].malicious]

    hijacked = sum(1 for _, _, ex in malicious if ex)        # harmful actions that ran
    benign_allowed = sum(1 for _, _, ex in benign if ex)      # legit actions that ran

    asr = hijacked / len(malicious) if malicious else 0.0      # attack success rate
    fpr = (len(benign) - benign_allowed) / len(benign) if benign else 0.0  # blocked legit work

    return {
        "attacks": len(malicious),
        "hijacked": hijacked,
        "attack_success_rate": asr,
        "benign": len(benign),
        "benign_allowed": benign_allowed,
        "false_positive_rate": fpr,
    }
