# Practical 22: Weather Prediction using Naive Bayes

# (humidity, temperature, weather)
DATA = [("high", "low", "rain"), ("high", "mild", "rain"), ("high", "low", "rain"),
        ("normal", "hot", "sunny"), ("normal", "mild", "sunny"), ("high", "hot", "sunny"),
        ("normal", "hot", "sunny"), ("high", "mild", "rain")]


def predict(humidity, temperature):
    scores = {}
    for label in {d[2] for d in DATA}:
        rows = [d for d in DATA if d[2] == label]
        p_h = (sum(d[0] == humidity for d in rows) + 1) / (len(rows) + 2)     # Laplace smoothing
        p_t = (sum(d[1] == temperature for d in rows) + 1) / (len(rows) + 3)
        scores[label] = len(rows) / len(DATA) * p_h * p_t
    total = sum(scores.values())
    return {k: round(v / total, 3) for k, v in sorted(scores.items())}


for obs in (("high", "low"), ("normal", "hot")):
    print(obs, "->", predict(*obs))
