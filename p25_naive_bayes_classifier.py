from collections import Counter, defaultdict

FEATURES = ["Outlook", "Temperature", "Humidity", "Wind"]

DATA = [
    ("Sunny", "Hot", "High", "Weak", "No"),
    ("Sunny", "Hot", "High", "Strong", "No"),
    ("Overcast", "Hot", "High", "Weak", "Yes"),
    ("Rain", "Mild", "High", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"),
    ("Sunny", "Mild", "High", "Weak", "No"),
    ("Sunny", "Cool", "Normal", "Weak", "Yes"),
    ("Rain", "Mild", "Normal", "Weak", "Yes"),
    ("Sunny", "Mild", "Normal", "Strong", "Yes"),
    ("Overcast", "Mild", "High", "Strong", "Yes"),
    ("Overcast", "Hot", "Normal", "Weak", "Yes"),
    ("Rain", "Mild", "High", "Strong", "No"),
]


class NaiveBayes:
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, rows):
        self.class_counts = Counter(r[-1] for r in rows)
        self.total = len(rows)
        self.counts = defaultdict(Counter)
        self.values = defaultdict(set)
        for r in rows:
            label = r[-1]
            for i, v in enumerate(r[:-1]):
                self.counts[(i, label)][v] += 1
                self.values[i].add(v)
        return self

    def prior(self, label):
        return self.class_counts[label] / self.total

    def likelihood(self, i, value, label):
        num = self.counts[(i, label)][value] + self.alpha
        den = self.class_counts[label] + self.alpha * len(self.values[i])
        return num / den

    def posterior(self, sample):
        scores = {}
        for label in self.class_counts:
            p = self.prior(label)
            for i, v in enumerate(sample):
                p *= self.likelihood(i, v, label)
            scores[label] = p
        total = sum(scores.values())
        return scores, {k: v / total for k, v in scores.items()}

    def predict(self, sample):
        _, norm = self.posterior(sample)
        return max(norm, key=norm.get)


if __name__ == "__main__":
    model = NaiveBayes(alpha=1.0).fit(DATA)

    print("Class priors")
    for label in sorted(model.class_counts):
        print(f"  P({label}) = {model.class_counts[label]}/{model.total} = {model.prior(label):.4f}")
    print()

    print("Conditional probabilities with Laplace smoothing")
    for i, name in enumerate(FEATURES):
        for label in sorted(model.class_counts):
            parts = ", ".join(
                f"P({v}|{label}) = {model.likelihood(i, v, label):.3f}" for v in sorted(model.values[i])
            )
            print(f"  {name}: {parts}")
    print()

    queries = [
        ("Sunny", "Cool", "High", "Strong"),
        ("Overcast", "Mild", "Normal", "Weak"),
        ("Rain", "Hot", "High", "Strong"),
    ]
    for q in queries:
        raw, norm = model.posterior(q)
        print("Query:", dict(zip(FEATURES, q)))
        for label in sorted(raw):
            print(f"  P({label}) x product of likelihoods = {raw[label]:.6f}, posterior = {norm[label]:.4f}")
        print("  Prediction:", model.predict(q))
        print()

    correct = sum(1 for r in DATA if model.predict(r[:-1]) == r[-1])
    print(f"Training accuracy: {correct}/{len(DATA)} = {100 * correct / len(DATA):.2f}%")

# OUTPUT:
#
# Class priors
#   P(No) = 5/14 = 0.3571
#   P(Yes) = 9/14 = 0.6429
#
# Conditional probabilities with Laplace smoothing
#   Outlook: P(Overcast|No) = 0.125, P(Rain|No) = 0.375, P(Sunny|No) = 0.500
#   Outlook: P(Overcast|Yes) = 0.417, P(Rain|Yes) = 0.333, P(Sunny|Yes) = 0.250
#   Temperature: P(Cool|No) = 0.250, P(Hot|No) = 0.375, P(Mild|No) = 0.375
#   Temperature: P(Cool|Yes) = 0.333, P(Hot|Yes) = 0.250, P(Mild|Yes) = 0.417
#   Humidity: P(High|No) = 0.714, P(Normal|No) = 0.286
#   Humidity: P(High|Yes) = 0.364, P(Normal|Yes) = 0.636
#   Wind: P(Strong|No) = 0.571, P(Weak|No) = 0.429
#   Wind: P(Strong|Yes) = 0.364, P(Weak|Yes) = 0.636
#
# Query: {'Outlook': 'Sunny', 'Temperature': 'Cool', 'Humidity': 'High', 'Wind': 'Strong'}
#   P(No) x product of likelihoods = 0.018222, posterior = 0.7201
#   P(Yes) x product of likelihoods = 0.007084, posterior = 0.2799
#   Prediction: No
#
# Query: {'Outlook': 'Overcast', 'Temperature': 'Mild', 'Humidity': 'Normal', 'Wind': 'Weak'}
#   P(No) x product of likelihoods = 0.002050, posterior = 0.0434
#   P(Yes) x product of likelihoods = 0.045196, posterior = 0.9566
#   Prediction: Yes
#
# Query: {'Outlook': 'Rain', 'Temperature': 'Hot', 'Humidity': 'High', 'Wind': 'Strong'}
#   P(No) x product of likelihoods = 0.020499, posterior = 0.7432
#   P(Yes) x product of likelihoods = 0.007084, posterior = 0.2568
#   Prediction: No
#
# Training accuracy: 13/14 = 92.86%
