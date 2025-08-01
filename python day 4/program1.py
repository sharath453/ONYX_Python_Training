class UnderagePatientError(Exception):
    pass  


def check_eligibility(age, symptoms, chronic=True):
    # Check if the patient is underage
    if age < 18:
        raise UnderagePatientError("Patient is under 18 and not eligible for checkup.")
    
    # Check if both 'fever' and 'cough' are in the symptoms list
    if "fever" in symptoms and "cough" in symptoms:
        return "Test for COVID-19 recommended"
    
    # Check if the patient has a chronic illness and is older than 60
    if chronic and age > 60:
        return "Priority checkup advised"
    
    # If none of the above conditions are true, return a general message
    return "General consultation"

try:
    # You can change the age, symptoms, and chronic values here to test
    result = check_eligibility(177, ["headache"], chronic=False)
    print("Result:", result)

except UnderagePatientError as e:
    print("Error:", e)
