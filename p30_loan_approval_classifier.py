import math

FEATURES = ["income", "credit_score", "loan_amount", "years_employed"]

DATA = [
    (85000, 780, 200000, 8, 1), (30000, 540, 250000, 1, 0), (62000, 710, 150000, 5, 1),
    (28000, 600, 100000, 2, 0), (95000, 800, 300000, 10, 1), (22000, 520, 180000, 0, 0),
    (54000, 690, 120000, 4, 1), (35000, 580, 220000, 1, 0), (72000, 740, 180000, 6, 1),
    (41000, 650, 90000, 3, 1), (26000, 500, 160000, 1, 0), (110000, 820, 350000, 12, 1),
    (33000, 560, 140000, 2, 0), (58000, 700, 200000, 5, 1), (45000, 610, 260000, 2, 0),
    (67000, 730, 130000, 7, 1), (24000, 530, 120000, 0, 0), (80000, 760, 240000, 9, 1),
    (38000, 590, 80000, 2, 0), (50000, 670, 110000, 4, 1), (29000, 570, 200000, 1, 0),
    (90000, 790, 280000, 11, 1), (47000, 640, 170000, 3, 1), (31000, 550, 90000, 1, 0),
    (60000, 720, 220000, 6, 1), (36000, 620, 300000, 2, 0), (74000, 750, 160000, 8, 1),
    (27000, 510, 130000, 0, 0), (52000, 680, 140000, 4, 1), (43000, 600, 240000, 3, 0),
]

train = [row for i, row in enumerate(DATA) if i % 3 != 0]
test = [row for i, row in enumerate(DATA) if i % 3 == 0]

n = len(FEATURES)
means = [sum(r[j] for r in train) / len(train) for j in range(n)]
stds = [math.sqrt(sum((r[j] - means[j]) ** 2 for r in train) / len(train)) for j in range(n)]


def scale(row):
    return [(row[j] - means[j]) / stds[j] for j in range(n)]


def distance(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def knn_predict(row, k=3):
    point = scale(row)
    neighbours = sorted(((distance(point, scale(t)), t[-1]) for t in train), key=lambda d: d[0])[:k]
    votes = sum(label for _, label in neighbours)
    return 1 if votes * 2 > k else 0


def rule_predict(row):
    income, score, amount, years, *_ = row
    emi_ratio = amount / (income * 5)
    return 1 if score >= 640 and years >= 2 and emi_ratio <= 0.6 else 0


def metrics(actual, predicted):
    tp = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 1)
    tn = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 0)
    fp = sum(1 for a, p in zip(actual, predicted) if a == 0 and p == 1)
    fn = sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 0)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / len(actual)
    return tp, tn, fp, fn, accuracy, precision, recall, f1


def report(name, actual, predicted):
    tp, tn, fp, fn, accuracy, precision, recall, f1 = metrics(actual, predicted)
    print(name)
    print(f"  TP={tp} TN={tn} FP={fp} FN={fn}")
    print(f"  Accuracy  = {accuracy:.4f}")
    print(f"  Precision = {precision:.4f}")
    print(f"  Recall    = {recall:.4f}")
    print(f"  F1-score  = {f1:.4f}")
    print()


if __name__ == "__main__":
    actual = [r[-1] for r in test]
    print(f"Training records: {len(train)}, test records: {len(test)}\n")
    report("k-Nearest Neighbours (k=3, standardised features)", actual, [knn_predict(r) for r in test])
    report("Rule-based classifier", actual, [rule_predict(r) for r in test])

    print("Decisions for new applicants (k-NN)")
    for name, applicant in [
        ("Applicant A", (70000, 735, 150000, 6)),
        ("Applicant B", (28000, 545, 200000, 1)),
        ("Applicant C", (48000, 630, 180000, 3)),
    ]:
        print(f"  {name}: {dict(zip(FEATURES, applicant))} -> {'APPROVED' if knn_predict(applicant) else 'REJECTED'}")

# OUTPUT:
#
# Training records: 20, test records: 10
#
# k-Nearest Neighbours (k=3, standardised features)
#   TP=6 TN=4 FP=0 FN=0
#   Accuracy  = 1.0000
#   Precision = 1.0000
#   Recall    = 1.0000
#   F1-score  = 1.0000
#
# Rule-based classifier
#   TP=4 TN=4 FP=0 FN=2
#   Accuracy  = 0.8000
#   Precision = 1.0000
#   Recall    = 0.6667
#   F1-score  = 0.8000
#
# Decisions for new applicants (k-NN)
#   Applicant A: {'income': 70000, 'credit_score': 735, 'loan_amount': 150000, 'years_employed': 6} -> APPROVED
#   Applicant B: {'income': 28000, 'credit_score': 545, 'loan_amount': 200000, 'years_employed': 1} -> REJECTED
#   Applicant C: {'income': 48000, 'credit_score': 630, 'loan_amount': 180000, 'years_employed': 3} -> APPROVED
