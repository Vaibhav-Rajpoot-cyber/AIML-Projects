from collections import Counter, defaultdict

DATA = [
    (34, 35, "sunny"), (32, 40, "sunny"), (36, 30, "sunny"), (31, 45, "sunny"),
    (33, 38, "sunny"), (35, 42, "sunny"), (29, 55, "sunny"),
    (26, 85, "rainy"), (24, 90, "rainy"), (22, 88, "rainy"), (27, 82, "rainy"),
    (25, 92, "rainy"), (23, 80, "rainy"), (28, 78, "rainy"),
    (27, 65, "cloudy"), (25, 70, "cloudy"), (21, 60, "cloudy"), (24, 68, "cloudy"),
    (26, 62, "cloudy"), (20, 72, "cloudy"), (30, 66, "cloudy"),
    (14, 55, "cloudy"), (12, 85, "rainy"), (15, 40, "sunny"),
]


def temperature_band(t):
    if t < 18:
        return "cool"
    if t < 28:
        return "mild"
    return "hot"


def humidity_band(h):
    if h < 50:
        return "low"
    if h < 75:
        return "medium"
    return "high"


class WeatherModel:
    def __init__(self, data, alpha=1):
        self.alpha = alpha
        self.labels = Counter(label for _, _, label in data)
        self.total = len(data)
        self.temp = defaultdict(Counter)
        self.hum = defaultdict(Counter)
        for t, h, label in data:
            self.temp[label][temperature_band(t)] += 1
            self.hum[label][humidity_band(h)] += 1
        self.temp_values = ["cool", "mild", "hot"]
        self.hum_values = ["low", "medium", "high"]

    def prior(self, label):
        return self.labels[label] / self.total

    def likelihood(self, counter, value, label, n_values):
        return (counter[label][value] + self.alpha) / (self.labels[label] + self.alpha * n_values)

    def predict(self, temperature, humidity):
        t_band, h_band = temperature_band(temperature), humidity_band(humidity)
        scores = {}
        for label in self.labels:
            scores[label] = (
                self.prior(label)
                * self.likelihood(self.temp, t_band, label, len(self.temp_values))
                * self.likelihood(self.hum, h_band, label, len(self.hum_values))
            )
        total = sum(scores.values())
        return {label: s / total for label, s in scores.items()}, t_band, h_band


if __name__ == "__main__":
    model = WeatherModel(DATA)
    print("Priors:", {k: round(model.prior(k), 3) for k in sorted(model.labels)})
    print()
    for temp, hum in [(35, 30), (24, 90), (25, 65), (13, 80), (30, 85), (18, 50)]:
        posterior, t_band, h_band = model.predict(temp, hum)
        best = max(posterior, key=posterior.get)
        probs = ", ".join(f"{k}={v:.3f}" for k, v in sorted(posterior.items()))
        print(f"Temperature {temp}C ({t_band}), humidity {hum}% ({h_band}) -> {best.upper()}  [{probs}]")

# OUTPUT:
#
# Priors: {'cloudy': 0.333, 'rainy': 0.333, 'sunny': 0.333}
#
# Temperature 35C (hot), humidity 30% (low) -> SUNNY  [cloudy=0.029, rainy=0.029, sunny=0.941]
# Temperature 24C (mild), humidity 90% (high) -> RAINY  [cloudy=0.099, rainy=0.887, sunny=0.014]
# Temperature 25C (mild), humidity 65% (medium) -> CLOUDY  [cloudy=0.875, rainy=0.097, sunny=0.028]
# Temperature 13C (cool), humidity 80% (high) -> RAINY  [cloudy=0.091, rainy=0.818, sunny=0.091]
# Temperature 30C (hot), humidity 85% (high) -> RAINY  [cloudy=0.071, rainy=0.643, sunny=0.286]
# Temperature 18C (mild), humidity 50% (medium) -> CLOUDY  [cloudy=0.875, rainy=0.097, sunny=0.028]
