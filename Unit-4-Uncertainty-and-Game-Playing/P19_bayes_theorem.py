# Practical 19: Bayes' Theorem

prior = 0.01          # P(disease)
sensitivity = 0.95    # P(positive | disease)
false_positive = 0.05 # P(positive | no disease)

evidence = sensitivity * prior + false_positive * (1 - prior)
posterior = sensitivity * prior / evidence

print(f"P(positive) = {evidence:.4f}")
print(f"P(disease | positive) = {posterior:.4f}")
