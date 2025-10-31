rules = {
    "Flu": [
                {"fever": True, "cough": True, "headache": False},
                {"fever": True, "cough": False, "headache": True}
            ],

    "Pneumonia": [
                {"fever": True, "cough": True, "difficulty_breathing": True},
                {"fever": True, "cough": False, "difficulty_breathing": True}
            ],

    "Common Cold": [
                {"fever": False, "cough": True, "headache": False},
                {"fever": False, "cough": True, "headache": True}
            ],

    "Migraine": [
                {"fever": False, "cough": False, "headache": True}
            ]
}

symptoms = ["fever","cough","headache","difficulty_breathing"]

digno = {}

print("Running dygnosis reply with yes/no")
for sym in symptoms:

    respone = input(f"Do you have {sym} : ")

    respone = respone.strip().lower()

    digno[sym] = respone == "yes"

medication = []

for disease, rule in rules.items():
    for r in rule:
        if all(digno[symt] == r[symt] for symt in r):
            medication.append(disease)

print(medication)
    