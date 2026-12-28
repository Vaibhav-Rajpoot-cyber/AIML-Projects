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

# OUTPUT:
#
# Patient 1
#   Evidence: {'fever': 0.9, 'cough': 0.8, 'body_ache': 0.7, 'fatigue': 0.6}
#   R1: min CF of ['fever', 'cough'] = 0.80, rule CF = 0.70, contribution = 0.560, CF(flu) = 0.560
#   R2: min CF of ['body_ache', 'fatigue'] = 0.60, rule CF = 0.60, contribution = 0.360, CF(flu) = 0.718
#   R4: min CF of ['fever'] = 0.90, rule CF = -0.40, contribution = -0.360, CF(common_cold) = -0.360
#   R5: min CF of ['flu'] = 0.72, rule CF = 0.90, contribution = 0.647, CF(rest_and_fluids) = 0.647
#   R7: min CF of ['common_cold'] = -0.36, rule CF = 0.50, contribution = -0.180, CF(rest_and_fluids) = 0.569
#   Result: flu = 0.718 (strong)
#   Result: rest_and_fluids = 0.569 (moderate)
#   Result: common_cold = -0.360 (against)
#
# Patient 2
#   Evidence: {'runny_nose': 0.9, 'sneezing': 0.8, 'fever': 0.3}
#   R3: min CF of ['runny_nose', 'sneezing'] = 0.80, rule CF = 0.65, contribution = 0.520, CF(common_cold) = 0.520
#   R4: min CF of ['fever'] = 0.30, rule CF = -0.40, contribution = -0.120, CF(common_cold) = 0.455
#   R7: min CF of ['common_cold'] = 0.45, rule CF = 0.50, contribution = 0.227, CF(rest_and_fluids) = 0.227
#   Result: common_cold = 0.455 (moderate)
#   Result: rest_and_fluids = 0.227 (weak)
#
# Patient 3
#   Evidence: {'fever': 0.8, 'cough': 0.6, 'high_risk_patient': 1.0}
#   R1: min CF of ['fever', 'cough'] = 0.60, rule CF = 0.70, contribution = 0.420, CF(flu) = 0.420
#   R4: min CF of ['fever'] = 0.80, rule CF = -0.40, contribution = -0.320, CF(common_cold) = -0.320
#   R5: min CF of ['flu'] = 0.42, rule CF = 0.90, contribution = 0.378, CF(rest_and_fluids) = 0.378
#   R6: min CF of ['flu', 'high_risk_patient'] = 0.42, rule CF = 0.80, contribution = 0.336, CF(see_a_doctor) = 0.336
#   R7: min CF of ['common_cold'] = -0.32, rule CF = 0.50, contribution = -0.160, CF(rest_and_fluids) = 0.260
#   Result: flu = 0.420 (moderate)
#   Result: see_a_doctor = 0.336 (weak)
#   Result: rest_and_fluids = 0.260 (weak)
#   Result: common_cold = -0.320 (against)
