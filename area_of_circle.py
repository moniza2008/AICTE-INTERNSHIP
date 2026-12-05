
import math

def area_of_circle(radius):
    return math.pi * radius * radius

radius = float(input("Enter the radius: "))

if radius >= 0:
    area = area_of_circle(radius)
    print("Area of the circle:", round(area, 2))
else:
    print("Radius cannot be negative.")