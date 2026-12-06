

"""
bmi < 19  underweight

19-25 healthy 

25 - 30 over weight

above 30 obese

"""

height_in_cm = int(input("enter height in cm"))

weight_in_kg = int(input("enter weight in kg"))

height_in_meter = height_in_cm / 100

bmi = weight_in_kg / (height_in_meter**2)


if bmi < 19:

    print("underweight")

elif bmi < 25:

    print("normal")

elif bmi < 30:

    print("overweight")

else:

    print("obese")
