# Practical 25: Naive Bayes Classifier

# (outlook, windy, play)
DATA = [("sunny", "no", "yes"), ("sunny", "yes", "no"), ("rainy", "yes", "no"),
        ("overcast", "no", "yes"), ("rainy", "no", "yes"), ("sunny", "no", "yes"),
        ("rainy", "yes", "no"), ("overcast", "yes", "yes")]


def classify(outlook, windy):
    scores = {}
    for label in ("yes", "no"):
        rows = [d for d in DATA if d[2] == label]
        p = len(rows) / len(DATA)
        p *= (sum(d[0] == outlook for d in rows) + 1) / (len(rows) + 3)
        p *= (sum(d[1] == windy for d in rows) + 1) / (len(rows) + 2)
        scores[label] = p
    total = sum(scores.values())
    return max(scores, key=scores.get), {k: round(v / total, 3) for k, v in scores.items()}


for sample in (("sunny", "no"), ("rainy", "yes")):
    print(sample, "->", classify(*sample))
