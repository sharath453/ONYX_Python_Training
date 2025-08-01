shape=input("Enter the shape: ")

def findarea(shape):
    if shape == "circle":
        radius = float(input("Enter the radius: "))
        area = 3.14 * radius * radius
    elif shape == "square":
        side = float(input("Enter the length: "))
        area = side * side
    elif shape == "rectangle":
        length = float(input("Enter the length: "))
        width = float(input("Enter the width: "))
        area = length * width
    else:
        area = None
    return area