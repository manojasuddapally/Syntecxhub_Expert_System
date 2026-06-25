# Rule-Based Expert System using Forward Chaining

rules = [
    {
        "conditions": ["fever", "cough"],
        "conclusion": "flu"
    },
    {
        "conditions": ["flu", "body_pain"],
        "conclusion": "viral_infection"
    },
    {
        "conditions": ["headache", "fever"],
        "conclusion": "migraine"
    }
]

facts = set()

print("===================================")
print(" Rule-Based Expert System ")
print("===================================")
print("Enter symptoms one by one.")
print("Type 'done' when finished.\n")

while True:
    symptom = input("Enter symptom: ").strip().lower()

    if symptom == "done":
        break

    facts.add(symptom)

inference_log = []

changed = True

while changed:
    changed = False

    for rule in rules:
        if all(condition in facts for condition in rule["conditions"]):

            if rule["conclusion"] not in facts:
                facts.add(rule["conclusion"])

                inference_log.append(
                    f"{' + '.join(rule['conditions'])} -> {rule['conclusion']}"
                )

                changed = True

print("\n===================================")
print(" Results ")
print("===================================")

for fact in facts:
    print("-", fact)

print("\n===================================")
print(" Inference Steps ")
print("===================================")

if inference_log:
    for step in inference_log:
        print(step)
else:
    print("No conclusions could be inferred.")