weight = float(input("Enter your weight: "))
unit = input("Unit in K or L? ")


if type(weight)!=float:
    print("Invalid input")
if unit=="K":
    weight = weight*2.205
    unit = "Lbs"
elif unit=="L":
    weight = weight/2.205
    unit = "Kgs"
else:
    print(f"invalid unit")

print(f"Your weight is {round(weight,1)} {unit}")