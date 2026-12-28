RULES = [
    ("R1", {"engine_does_not_crank", "lights_dim"}, "weak_battery"),
    ("R2", {"engine_does_not_crank", "clicking_sound"}, "faulty_starter_motor"),
    ("R3", {"engine_cranks", "engine_does_not_start", "fuel_gauge_empty"}, "out_of_fuel"),
    ("R4", {"engine_cranks", "engine_does_not_start", "fuel_smell_absent"}, "fuel_pump_failure"),
    ("R5", {"engine_overheating", "coolant_low"}, "coolant_leak"),
    ("R6", {"engine_overheating", "coolant_ok", "radiator_fan_silent"}, "radiator_fan_failure"),
    ("R7", {"white_smoke_from_exhaust", "coolant_low"}, "blown_head_gasket"),
    ("R8", {"squealing_brakes", "brake_pedal_soft"}, "worn_brake_pads"),
    ("R9", {"weak_battery"}, "recharge_or_replace_battery"),
    ("R10", {"faulty_starter_motor"}, "replace_starter_motor"),
    ("R11", {"out_of_fuel"}, "refuel_vehicle"),
    ("R12", {"coolant_leak"}, "inspect_hoses_and_refill_coolant"),
    ("R13", {"worn_brake_pads"}, "replace_brake_pads"),
]

DIAGNOSES = {
    "weak_battery", "faulty_starter_motor", "out_of_fuel", "fuel_pump_failure",
    "coolant_leak", "radiator_fan_failure", "blown_head_gasket", "worn_brake_pads",
}


def infer(symptoms):
    facts = set(symptoms)
    fired = []
    changed = True
    while changed:
        changed = False
        for name, conditions, conclusion in RULES:
            if conclusion not in facts and conditions <= facts:
                facts.add(conclusion)
                fired.append((name, conditions, conclusion))
                changed = True
    return facts, fired


def diagnose(title, symptoms):
    print(title)
    print("  Observed:", ", ".join(sorted(symptoms)))
    facts, fired = infer(symptoms)
    if not fired:
        print("  No rule matched, take the car to a mechanic\n")
        return
    for name, conditions, conclusion in fired:
        print(f"  {name}: IF {' AND '.join(sorted(conditions))} THEN {conclusion}")
    found = sorted(facts & DIAGNOSES)
    print("  Diagnosis:", ", ".join(found) if found else "none")
    actions = sorted(f for f in facts if f.startswith(("recharge", "replace", "refuel", "inspect")))
    print("  Recommended action:", ", ".join(actions) if actions else "none")
    print()


if __name__ == "__main__":
    diagnose("Case 1", {"engine_does_not_crank", "lights_dim"})
    diagnose("Case 2", {"engine_cranks", "engine_does_not_start", "fuel_gauge_empty"})
    diagnose("Case 3", {"engine_overheating", "coolant_low", "white_smoke_from_exhaust"})
    diagnose("Case 4", {"squealing_brakes", "brake_pedal_soft"})
    diagnose("Case 5", {"strange_smell"})

# OUTPUT:
#
# Case 1
#   Observed: engine_does_not_crank, lights_dim
#   R1: IF engine_does_not_crank AND lights_dim THEN weak_battery
#   R9: IF weak_battery THEN recharge_or_replace_battery
#   Diagnosis: weak_battery
#   Recommended action: recharge_or_replace_battery
#
# Case 2
#   Observed: engine_cranks, engine_does_not_start, fuel_gauge_empty
#   R3: IF engine_cranks AND engine_does_not_start AND fuel_gauge_empty THEN out_of_fuel
#   R11: IF out_of_fuel THEN refuel_vehicle
#   Diagnosis: out_of_fuel
#   Recommended action: refuel_vehicle
#
# Case 3
#   Observed: coolant_low, engine_overheating, white_smoke_from_exhaust
#   R5: IF coolant_low AND engine_overheating THEN coolant_leak
#   R7: IF coolant_low AND white_smoke_from_exhaust THEN blown_head_gasket
#   R12: IF coolant_leak THEN inspect_hoses_and_refill_coolant
#   Diagnosis: blown_head_gasket, coolant_leak
#   Recommended action: inspect_hoses_and_refill_coolant
#
# Case 4
#   Observed: brake_pedal_soft, squealing_brakes
#   R8: IF brake_pedal_soft AND squealing_brakes THEN worn_brake_pads
#   R13: IF worn_brake_pads THEN replace_brake_pads
#   Diagnosis: worn_brake_pads
#   Recommended action: replace_brake_pads
#
# Case 5
#   Observed: strange_smell
#   No rule matched, take the car to a mechanic
