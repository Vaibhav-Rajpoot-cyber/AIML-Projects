def confusion_counts(actual, predicted, positive=1):
    tp = tn = fp = fn = 0
    for a, p in zip(actual, predicted):
        if a == positive and p == positive:
            tp += 1
        elif a != positive and p != positive:
            tn += 1
        elif a != positive and p == positive:
            fp += 1
        else:
            fn += 1
    return tp, tn, fp, fn


def accuracy_percent(tp, tn, fp, fn):
    total = tp + tn + fp + fn
    return 100 * (tp + tn) / total if total else 0.0


def show_matrix(tp, tn, fp, fn):
    print("                  Predicted Positive   Predicted Negative")
    print(f"Actual Positive   TP = {tp:<14} FN = {fn}")
    print(f"Actual Negative   FP = {fp:<14} TN = {tn}")


if __name__ == "__main__":
    actual = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0]
    predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0]

    tp, tn, fp, fn = confusion_counts(actual, predicted)
    print("Computed from actual and predicted labels")
    show_matrix(tp, tn, fp, fn)
    print(f"Accuracy = (TP + TN) / (TP + TN + FP + FN) = ({tp} + {tn}) / {tp + tn + fp + fn}")
    print(f"Accuracy = {accuracy_percent(tp, tn, fp, fn):.2f}%")
    print()

    tp, tn, fp, fn = 50, 35, 10, 5
    print("Computed from a given confusion matrix")
    show_matrix(tp, tn, fp, fn)
    print(f"Accuracy = {accuracy_percent(tp, tn, fp, fn):.2f}%")

# OUTPUT:
#
# Computed from actual and predicted labels
#                   Predicted Positive   Predicted Negative
# Actual Positive   TP = 8              FN = 2
# Actual Negative   FP = 2              TN = 8
# Accuracy = (TP + TN) / (TP + TN + FP + FN) = (8 + 8) / 20
# Accuracy = 80.00%
#
# Computed from a given confusion matrix
#                   Predicted Positive   Predicted Negative
# Actual Positive   TP = 50             FN = 5
# Actual Negative   FP = 10             TN = 35
# Accuracy = 85.00%
