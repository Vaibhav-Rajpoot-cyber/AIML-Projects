def combine(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


RULES = [
    ("R1", ["fever", "cough"], "flu", 0.70),
    ("R2", ["body_ache", "fatigue"], "flu", 0.60),
    ("R3", ["runny_nose", "sneezing"], "common_cold", 0.65),
    ("R4", ["fever"], "common_cold", -0.40),
    ("R5", ["flu"], "rest_and_fluids", 0.90),
    ("R6", ["flu", "high_risk_patient"], "see_a_doctor", 0.80),
    ("R7", ["common_cold"], "rest_and_fluids", 0.50),
]


def run_inference(evidence):
    belief = dict(evidence)
    log = []
    for name, premises, conclusion, rule_cf in RULES:
        if all(p in belief for p in premises):
            premise_cf = min(belief[p] for p in premises)
            contribution = premise_cf * rule_cf
            if conclusion in belief:
                updated = combine(belief[conclusion], contribution)
            else:
                updated = contribution
            log.append((name, premises, premise_cf, rule_cf, contribution, updated, conclusion))
            belief[conclusion] = updated
    return belief, log


def report(title, evidence):
    print(title)
    print("  Evidence:", {k: v for k, v in evidence.items()})
    belief, log = run_inference(evidence)
    for name, premises, pcf, rcf, contrib, updated, conclusion in log:
        print(f"  {name}: min CF of {premises} = {pcf:.2f}, rule CF = {rcf:.2f}, "
              f"contribution = {contrib:.3f}, CF({conclusion}) = {updated:.3f}")
    conclusions = {k: v for k, v in belief.items() if k not in evidence}
    for k, v in sorted(conclusions.items(), key=lambda kv: -kv[1]):
        level = "strong" if v >= 0.7 else "moderate" if v >= 0.4 else "weak" if v > 0 else "against"
        print(f"  Result: {k} = {v:.3f} ({level})")
    print()


if __name__ == "__main__":
    report("Patient 1", {"fever": 0.9, "cough": 0.8, "body_ache": 0.7, "fatigue": 0.6})
    report("Patient 2", {"runny_nose": 0.9, "sneezing": 0.8, "fever": 0.3})
    report("Patient 3", {"fever": 0.8, "cough": 0.6, "high_risk_patient": 1.0})
