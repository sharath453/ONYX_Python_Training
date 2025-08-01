#in python we can pass the many String to a single variable to a function, but we have to make (*args) in the function to recieve the paramenter
#enumarete is used to split the symtoms into separate separet string
def find_the_decese(patient_id, *Symtoms):
    print(f"the Sympotoms u are getting from the patint ID: {patient_id}")
    print(Symtoms)
    for i, sympton in enumerate(Symtoms):
        print(sympton)

find_the_decese("P0123", "fever", "Caugh", "cold")
