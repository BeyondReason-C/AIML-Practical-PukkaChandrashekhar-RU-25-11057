# Practical 27: Exam Performance Prediction

def predict(attendance, internal):
    """attendance in %, internal marks out of 30."""
    score = 0.4 * attendance + 0.6 * (internal / 30 * 100)
    if attendance < 60:
        return "At risk (low attendance)"
    if score >= 75:
        return "Likely distinction"
    if score >= 50:
        return "Likely pass"
    return "At risk"


for name, att, marks in (("Amit", 92, 27), ("Priya", 70, 16), ("Rahul", 55, 20), ("Neha", 65, 8)):
    print(f"{name}: {predict(att, marks)}")
