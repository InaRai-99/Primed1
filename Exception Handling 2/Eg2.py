import math
try:
    radius = float(input("Enter the radius: "))
    area = math.pi * radius ** 2
    print(f"Area of the circle is {area:.2f}")
except ValueError:
    print("Please enter a valid number.")