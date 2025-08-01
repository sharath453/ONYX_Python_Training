price = int(input("Enter the price of the item : "))
qty= int(input("Enter the qty of the item : "))

total_cost=price*qty
print("The totla cost is : ", total_cost)

discount = 0.1 * total_cost

print("The discount is : ", discount)
final_cost = total_cost - discount
print("The final cost is : ", final_cost)