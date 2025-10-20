weight = float(input("Enter your weight: "))
unit = input("Enter the unit (K for kilograms, L for pounds): ").upper()

if unit == "K":
    converted = weight * 2.20462
    print(f"Your weight in pounds is: {converted:.2f} lbs")
elif unit == "L":
    converted = weight / 2.20462
    print(f"Your weight in kilograms is: {converted:.2f} kg")
else:
    print("Invalid unit. Please enter 'K' or 'L'.")