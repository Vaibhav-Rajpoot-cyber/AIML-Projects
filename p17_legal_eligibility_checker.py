RULES = {
    "voting": [
        ("must be at least 18 years old", lambda p: p["age"] >= 18),
        ("must be a citizen", lambda p: p["citizen"]),
        ("must be registered on the electoral roll", lambda p: p["registered"]),
    ],
    "driving (geared vehicle)": [
        ("must be at least 18 years old", lambda p: p["age"] >= 18),
        ("must have passed the driving test", lambda p: p["passed_test"]),
        ("must have a learner's permit held for 30 days", lambda p: p["permit_days"] >= 30),
    ],
    "driving (gearless scooter up to 50cc)": [
        ("must be at least 16 years old", lambda p: p["age"] >= 16),
        ("must have passed the driving test", lambda p: p["passed_test"]),
    ],
    "full-time employment": [
        ("must be at least 18 years old", lambda p: p["age"] >= 18),
        ("must have valid identity proof", lambda p: p["id_proof"]),
    ],
    "non-hazardous part-time work": [
        ("must be at least 15 years old", lambda p: p["age"] >= 15),
        ("must have guardian consent when under 18", lambda p: p["age"] >= 18 or p["guardian_consent"]),
    ],
}


def check(person):
    results = {}
    for activity, conditions in RULES.items():
        failed = [text for text, test in conditions if not test(person)]
        results[activity] = failed
    return results


def show(person):
    print(f"Person: {person['name']} (age {person['age']})")
    for activity, failed in check(person).items():
        if failed:
            print(f"  {activity}: NOT eligible")
            for reason in failed:
                print(f"      failed rule: {reason}")
        else:
            print(f"  {activity}: eligible")
    print()


if __name__ == "__main__":
    people = [
        {"name": "Asha", "age": 24, "citizen": True, "registered": True, "passed_test": True,
         "permit_days": 90, "id_proof": True, "guardian_consent": False},
        {"name": "Ravi", "age": 17, "citizen": True, "registered": False, "passed_test": True,
         "permit_days": 0, "id_proof": True, "guardian_consent": True},
        {"name": "Meera", "age": 19, "citizen": True, "registered": False, "passed_test": False,
         "permit_days": 10, "id_proof": False, "guardian_consent": False},
        {"name": "Karan", "age": 14, "citizen": True, "registered": False, "passed_test": False,
         "permit_days": 0, "id_proof": False, "guardian_consent": True},
    ]
    for person in people:
        show(person)

# OUTPUT:
#
# Person: Asha (age 24)
#   voting: eligible
#   driving (geared vehicle): eligible
#   driving (gearless scooter up to 50cc): eligible
#   full-time employment: eligible
#   non-hazardous part-time work: eligible
#
# Person: Ravi (age 17)
#   voting: NOT eligible
#       failed rule: must be at least 18 years old
#       failed rule: must be registered on the electoral roll
#   driving (geared vehicle): NOT eligible
#       failed rule: must be at least 18 years old
#       failed rule: must have a learner's permit held for 30 days
#   driving (gearless scooter up to 50cc): eligible
#   full-time employment: NOT eligible
#       failed rule: must be at least 18 years old
#   non-hazardous part-time work: eligible
#
# Person: Meera (age 19)
#   voting: NOT eligible
#       failed rule: must be registered on the electoral roll
#   driving (geared vehicle): NOT eligible
#       failed rule: must have passed the driving test
#       failed rule: must have a learner's permit held for 30 days
#   driving (gearless scooter up to 50cc): NOT eligible
#       failed rule: must have passed the driving test
#   full-time employment: NOT eligible
#       failed rule: must have valid identity proof
#   non-hazardous part-time work: eligible
#
# Person: Karan (age 14)
#   voting: NOT eligible
#       failed rule: must be at least 18 years old
#       failed rule: must be registered on the electoral roll
#   driving (geared vehicle): NOT eligible
#       failed rule: must be at least 18 years old
#       failed rule: must have passed the driving test
#       failed rule: must have a learner's permit held for 30 days
#   driving (gearless scooter up to 50cc): NOT eligible
#       failed rule: must be at least 16 years old
#       failed rule: must have passed the driving test
#   full-time employment: NOT eligible
#       failed rule: must be at least 18 years old
#       failed rule: must have valid identity proof
#   non-hazardous part-time work: NOT eligible
#       failed rule: must be at least 15 years old
