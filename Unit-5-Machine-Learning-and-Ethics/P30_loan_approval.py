# Practical 30: Loan Approval Classifier

# (income in thousands, credit score, actual approval)
DATA = [(60, 750, 1), (25, 580, 0), (45, 700, 1), (80, 620, 0), (30, 720, 1),
        (55, 690, 1), (20, 710, 0), (70, 800, 1), (35, 640, 1), (40, 660, 0)]


def approve(income, credit):
    return int(income >= 30 and credit >= 650)


pairs = [(actual, approve(i, c)) for i, c, actual in DATA]
tp, fp, fn = pairs.count((1, 1)), pairs.count((0, 1)), pairs.count((1, 0))
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)

print(f"TP={tp} FP={fp} FN={fn}")
print(f"Precision={precision:.2f} Recall={recall:.2f} F1={f1:.2f}")
