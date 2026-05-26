print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    if donor_age < 18 and donor_weight < 50:
        print("Result: NOT ELIGIBLE. Reason: Age under 18 AND weight under 50 kg.")
    elif donor_age < 18:
        print("Result: NOT ELIGIBLE. Reason: Age under 18 years old.")
    else:
        print("Result: NOT ELIGIBLE. Reason: Weight under 50 kg.")