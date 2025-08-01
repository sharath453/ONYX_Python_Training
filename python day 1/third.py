print("pharmancy management")
print("Select the option form Bellow \n 1. pain Killer \n 2. Antacides \n 3. bangages")

option = input("Enter your option: ")
if option == 1:
    qty=int(input("Enter how many qty u want (100mg -100rs  and 250mg-150rs)"))
    if qty==100:
        price=100
    elif qty==200:
        price=150
else:
    print("enter the correct qty")

if option ==2:
    qty=int(input("Enter how many qty u want (100mg -50rs  and 250mg-70rs)"))
    if qty==100:
        price=50
    elif qty==200:
        price=70
else:
    print("enter the correct qty")

if option ==3:
    qty=int(input("Enter how many qty u want (bandage- 30RS)"))
    price=qty*30
else:
    print("enter the correct qty")




    



