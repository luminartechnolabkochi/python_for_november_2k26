"""
• Men: BMR = (10 × weight in kg) + (6.25 × height in cm) − (5 × age in years) + 5
• Women:  BMR = (10 × weight in kg) + (6.25 × height in cm) − (5 × age in years) − 161
"""

weight_in_kg = int(input("enter weight in kg :"))

height_in_cm = int(input("enter height in cm :"))

age  = int(input("enter age in years :"))

gender = input("enter gender male|female")

match gender:
    
    case "male":
       bmr = (10*weight_in_kg) + (6.25*height_in_cm) - (5*age) + 5

    case "female":

        bmr = (10*weight_in_kg) + (6.25*height_in_cm) - (5*age) - 161

print(bmr)

tdee = bmr*1.375

print(tdee)

