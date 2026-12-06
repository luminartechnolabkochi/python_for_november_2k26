"""
read num  
display fizz if num / by 3
display buzz if num / by 5
display fizzbuzz if num / by 3 and / by 5
dispaly numbe
25
15
"""

number = int(input("enter number "))

if number%3==0 and number%5==0:

    print("FIZZBUZZ")

elif number%5 ==0:

    print("BUZZ")

elif number%3==0:
    print("FIZZ")

else:
    print(number)