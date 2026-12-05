
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice: "))

if choice == 1:
    c = float(input("Enter Celsius: "))
    print("Fahrenheit:", round(celsius_to_fahrenheit(c), 2))

elif choice == 2:
    f = float(input("Enter Fahrenheit: "))
    print("Celsius:", round(fahrenheit_to_celsius(f), 2))

else:
    print("Invalid choice")
