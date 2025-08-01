def check_dosage(med_name, weight):
    try:
        # Check for negative weight
        if weight < 0:
            raise Exception("Weight cannot be negative")

        # Check the medicine name and calculate dosage
        if med_name.lower() == "paracetamol":
            dose = weight * 15
        elif med_name.lower() == "ibuprofen":
            dose = weight * 10
        else:
            raise ValueError("Unknown medication")

        print("Prescribed dosage:", dose, "mg")

    except ValueError as ve:
        print("Error:", ve)
    except Exception as e:
        print("Error:", e)

# Getting input from user
name = input("Enter medicine name (Paracetamol or Ibuprofen): ")
wt = int(input("Enter patient weight in kg: "))

# Call the function
check_dosage(name, wt)
