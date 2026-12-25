# Practical 21: Confidence Factors

def combine(cf1, cf2):
    """Combine two positive confidence factors."""
    return cf1 + cf2 * (1 - cf1)


RULES = [("fever", "flu", 0.6), ("cough", "flu", 0.5), ("cough", "cold", 0.4), ("sneezing", "cold", 0.7)]
observed = {"fever": 0.9, "cough": 0.8, "sneezing": 0.3}  # certainty of each symptom

result = {}
for symptom, disease, cf in RULES:
    if symptom in observed:
        result[disease] = combine(result.get(disease, 0), cf * observed[symptom])

for disease, cf in sorted(result.items(), key=lambda x: -x[1]):
    print(f"{disease}: confidence {cf:.2f}")
