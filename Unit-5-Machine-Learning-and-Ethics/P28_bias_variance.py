# Practical 28: Bias-Variance Tradeoff

import random

random.seed(1)


def make(n):
    data = []
    for _ in range(n):
        x = random.random()
        y = int(x > 0.5)
        if random.random() < 0.2:      # label noise
            y = 1 - y
        data.append((x, y))
    return data


def knn(train, x, k):
    near = sorted(train, key=lambda d: abs(d[0] - x))[:k]
    return int(sum(y for _, y in near) * 2 > k)


def accuracy(train, test, k):
    return sum(knn(train, x, k) == y for x, y in test) / len(test)


train, test = make(100), make(500)
print(" k   train   test")
for k in (1, 5, 15, 51, 99):
    print(f"{k:>2}   {accuracy(train, train, k):.2f}    {accuracy(train, test, k):.2f}")
print("Small k: high variance (overfits). Very large k: high bias (underfits).")
