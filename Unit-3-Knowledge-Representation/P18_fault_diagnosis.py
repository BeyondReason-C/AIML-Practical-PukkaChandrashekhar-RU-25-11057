# Practical 18: Car Fault Diagnosis Expert System

RULES = [
    ({"engine_not_starting", "lights_off"}, "Battery is dead"),
    ({"engine_not_starting", "fuel_gauge_empty"}, "Out of fuel"),
    ({"overheating", "coolant_low"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads are worn"),
]


def diagnose(symptoms):
    return [fault for conditions, fault in RULES if conditions <= symptoms]


for case in ({"engine_not_starting", "lights_off"}, {"overheating", "coolant_low", "brake_noise"}, {"flat_seat"}):
    print(sorted(case), "->", diagnose(case) or "Unknown fault, visit a mechanic")
