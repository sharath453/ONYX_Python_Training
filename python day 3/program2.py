#we can pass multiple parameters to a single parameter usng (**arge)
def create_pattient_report(**details):
    print("new Paient record : ")
    for key, value in details.items():
        print(f"{key.replace('_',' ').title()}: {value}")

create_pattient_report(patient_id="P123", Name="SHarath")
