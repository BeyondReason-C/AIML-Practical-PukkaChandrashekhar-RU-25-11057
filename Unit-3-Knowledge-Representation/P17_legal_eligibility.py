# Practical 17: Legal Eligibility Checker

# Simplified rules for demonstration only
def check(age, citizen, has_license_test):
    return {
        "vote": age >= 18 and citizen,
        "drive": age >= 18 and has_license_test,
        "work": age >= 14,
    }


for person in (("Amit", 20, True, True), ("Priya", 16, True, False), ("Rahul", 12, True, False)):
    name, *details = person
    result = check(*details)
    print(name, {k: "eligible" if v else "not eligible" for k, v in result.items()})
