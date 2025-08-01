#libraries in python
import math
from datetime import datetime

radius = int(input("Enter the radius : "))
area= math.pi*(radius**2)
print(f"the area of the circle is : {area}")


#printing the current date and time
now = datetime.now()
print("Current date and time:", now.strftime("%Y-%m-%d %H:%M:%S"))