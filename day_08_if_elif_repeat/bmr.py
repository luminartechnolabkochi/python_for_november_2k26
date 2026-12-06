"""
• Men: BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age in years) + 5
• Women: BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age in years) - 161
"""

weight = int(input("enter weight in kg"))

height = int(input("enter height in cm"))

age = int(input("enter age in years"))

gender = input("enter gender male|female")

if gender == "male":

    bmr = (10*weight) + (6.25 * height) -(5*age)+5

elif gender == "female":

    bmr = (10*weight) + (6.25 * height) -(5*age)-161

else:

    print("invalid gender")

tdee = bmr * 1.2

print(tdee)
