# Unit 5 Machine Learning and Ethics

## Practical 25: Naive Bayes Classifier

```
('sunny', 'no') -> ('yes', {'yes': 0.87, 'no': 0.13})
('rainy', 'yes') -> ('no', {'yes': 0.229, 'no': 0.771})
```

## Practical 26: Min-Max Scaling and Standardization

```
Original:      [10, 20, 30, 40, 50]
Min-Max:       [0.0, 0.25, 0.5, 0.75, 1.0]
Standardized:  [-1.414, -0.707, 0.0, 0.707, 1.414]
```

## Practical 27: Exam Performance Prediction

```
Amit: Likely distinction
Priya: Likely pass
Rahul: At risk (low attendance)
Neha: At risk
```

## Practical 28: Bias-Variance Tradeoff

```
 k   train   test
 1   1.00    0.69
 5   0.81    0.79
15   0.82    0.79
51   0.82    0.80
99   0.51    0.52
Small k: high variance (overfits). Very large k: high bias (underfits).
```

## Practical 29: Accuracy from a Confusion Matrix

```
TP=4 TN=4 FP=1 FN=1
Accuracy = 80.0%
```

## Practical 30: Loan Approval Classifier

```
TP=5 FP=1 FN=1
Precision=0.83 Recall=0.83 F1=0.83
```
