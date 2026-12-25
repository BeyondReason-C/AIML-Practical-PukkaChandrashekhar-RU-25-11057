# Practical 26: Min-Max Scaling and Standardization

from statistics import mean, pstdev

data = [10, 20, 30, 40, 50]
lo, hi = min(data), max(data)
mu, sd = mean(data), pstdev(data)

print("Original:     ", data)
print("Min-Max:      ", [round((x - lo) / (hi - lo), 3) for x in data])
print("Standardized: ", [round((x - mu) / sd, 3) for x in data])
