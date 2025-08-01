'''Q1. Patient Eligibility Check with Custom Exceptions
Write a function check_eligibility(age, symptoms, chronic=False) that:
	•	Raises UnderagePatientError if age < 18
	•	If fever and cough in symptoms, return "Test for COVID-19 recommended"
	•	If chronic is True and age > 60, return "Priority checkup advised"
	•	If none of thecse apply, return "General consultation"
Create and use a custom exception UnderagePatientError.'''

class UnderagePatientError(Exception):
    pass

def check_eligibility(age, symptoms, chronic=False):
	try:
		if age<18:
			raise UnderagePatientError("The Patient is underage")
		if "fever" and "cough" in symptoms:
			return "Test for COVID-19 recommended"
		if chronic==True and age>60:
			return "Priority checkup advised"
	except UnderagePatientError as e:
		return f"{e}"
	else:
		return "General consultation"
	
print(check_eligibility(20,["fever","cough","cold"],True))