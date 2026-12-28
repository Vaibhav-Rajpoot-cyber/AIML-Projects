import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=400, noise=0.35, random_state=3)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=3)


def verdict(train_acc, test_acc):
    gap = train_acc - test_acc
    if train_acc < 0.82 and gap < 0.06:
        return "high bias (underfitting)"
    if gap > 0.08:
        return "high variance (overfitting)"
    return "balanced"


print("Decision tree, increasing depth (complexity)")
print(f"{'max_depth':>10} {'train acc':>10} {'test acc':>10} {'gap':>8}  verdict")
best_depth, best_test = None, -1
for depth in [1, 2, 3, 4, 5, 6, 8, 10, 15, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    tr, te = tree.score(X_train, y_train), tree.score(X_test, y_test)
    if te > best_test:
        best_depth, best_test = depth, te
    print(f"{str(depth):>10} {tr:>10.3f} {te:>10.3f} {tr - te:>8.3f}  {verdict(tr, te)}")
print(f"Best depth on test data: {best_depth} with accuracy {best_test:.3f}")
print()

print("k-Nearest Neighbours, decreasing k increases complexity")
print(f"{'k':>10} {'train acc':>10} {'test acc':>10} {'gap':>8}  verdict")
best_k, best_test = None, -1
for k in [1, 3, 5, 9, 15, 25, 51, 101, 201]:
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train)
    tr, te = knn.score(X_train, y_train), knn.score(X_test, y_test)
    if te > best_test:
        best_k, best_test = k, te
    print(f"{k:>10} {tr:>10.3f} {te:>10.3f} {tr - te:>8.3f}  {verdict(tr, te)}")
print(f"Best k on test data: {best_k} with accuracy {best_test:.3f}")
print()

print("Prediction spread across 30 bootstrap resamples of the training data")
rng = np.random.default_rng(0)
for depth in [1, 4, None]:
    preds = []
    for _ in range(30):
        idx = rng.choice(len(X_train), size=len(X_train), replace=True)
        model = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train[idx], y_train[idx])
        preds.append(model.predict(X_test))
    preds = np.array(preds)
    disagreement = np.mean(preds.std(axis=0))
    print(f"  max_depth={str(depth):>4}: average prediction spread = {disagreement:.4f}")

# OUTPUT:
#
# Decision tree, increasing depth (complexity)
#  max_depth  train acc   test acc      gap  verdict
#          1      0.812      0.800    0.012  high bias (underfitting)
#          2      0.883      0.875    0.008  balanced
#          3      0.883      0.875    0.008  balanced
#          4      0.896      0.863    0.033  balanced
#          5      0.917      0.863    0.054  balanced
#          6      0.946      0.850    0.096  high variance (overfitting)
#          8      0.971      0.856    0.115  high variance (overfitting)
#         10      0.996      0.831    0.165  high variance (overfitting)
#         15      1.000      0.831    0.169  high variance (overfitting)
#       None      1.000      0.831    0.169  high variance (overfitting)
# Best depth on test data: 2 with accuracy 0.875
#
# k-Nearest Neighbours, decreasing k increases complexity
#          k  train acc   test acc      gap  verdict
#          1      1.000      0.812    0.188  high variance (overfitting)
#          3      0.912      0.844    0.069  balanced
#          5      0.883      0.869    0.015  balanced
#          9      0.904      0.881    0.023  balanced
#         15      0.896      0.887    0.008  balanced
#         25      0.875      0.900   -0.025  balanced
#         51      0.858      0.881   -0.023  balanced
#        101      0.854      0.825    0.029  balanced
#        201      0.746      0.725    0.021  high bias (underfitting)
# Best k on test data: 25 with accuracy 0.900
#
# Prediction spread across 30 bootstrap resamples of the training data
#   max_depth=   1: average prediction spread = 0.1299
#   max_depth=   4: average prediction spread = 0.1545
#   max_depth=None: average prediction spread = 0.1576
