import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

rows = [
    (95, 88, 1), (90, 80, 1), (88, 75, 1), (85, 70, 1), (82, 65, 1), (78, 60, 1),
    (92, 55, 1), (75, 68, 1), (72, 58, 1), (70, 62, 1), (68, 52, 1), (80, 48, 1),
    (65, 40, 0), (60, 45, 0), (58, 35, 0), (55, 50, 0), (50, 30, 0), (45, 42, 0),
    (40, 25, 0), (62, 28, 0), (52, 38, 0), (48, 33, 0), (85, 20, 0), (35, 55, 0),
    (74, 50, 1), (66, 47, 1), (57, 44, 0), (89, 35, 1), (53, 46, 0), (77, 41, 1),
]
data = pd.DataFrame(rows, columns=["attendance", "internal", "passed"])


def rule_based(attendance, internal):
    if attendance < 60:
        return 0
    return 1 if 0.5 * attendance + 0.5 * internal >= 55 else 0


X = data[["attendance", "internal"]]
y = data["passed"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)

scaler = StandardScaler().fit(X_train)
model = LogisticRegression().fit(scaler.transform(X_train), y_train)

ml_pred = model.predict(scaler.transform(X_test))
rule_pred = [rule_based(a, i) for a, i in zip(X_test["attendance"], X_test["internal"])]

print(f"Training records: {len(X_train)}, test records: {len(X_test)}")
print(f"Logistic regression test accuracy: {accuracy_score(y_test, ml_pred) * 100:.2f}%")
print(f"Rule-based test accuracy: {accuracy_score(y_test, rule_pred) * 100:.2f}%")
print(f"Rule-based accuracy on the full dataset: "
      f"{accuracy_score(y, [rule_based(a, i) for a, i in zip(X['attendance'], X['internal'])]) * 100:.2f}%")
print()

print("Predictions for new students")
for name, att, internal in [("Asha", 92, 78), ("Ravi", 68, 70), ("Meera", 80, 38), ("Karan", 78, 55), ("Divya", 60, 30)]:
    prob = model.predict_proba(scaler.transform(pd.DataFrame([[att, internal]], columns=["attendance", "internal"])))[0][1]
    ml = "PASS" if prob >= 0.5 else "FAIL"
    rb = "PASS" if rule_based(att, internal) else "FAIL"
    print(f"  {name}: attendance {att}%, internal {internal} -> model {ml} (pass probability {prob:.2f}), rules {rb}")

# OUTPUT:
#
# Training records: 21, test records: 9
# Logistic regression test accuracy: 100.00%
# Rule-based test accuracy: 100.00%
# Rule-based accuracy on the full dataset: 100.00%
#
# Predictions for new students
#   Asha: attendance 92%, internal 78 -> model PASS (pass probability 0.99), rules PASS
#   Ravi: attendance 68%, internal 70 -> model PASS (pass probability 0.89), rules PASS
#   Meera: attendance 80%, internal 38 -> model PASS (pass probability 0.58), rules PASS
#   Karan: attendance 78%, internal 55 -> model PASS (pass probability 0.84), rules PASS
#   Divya: attendance 60%, internal 30 -> model FAIL (pass probability 0.10), rules FAIL
