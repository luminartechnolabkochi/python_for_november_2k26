
number = int(input("enter number :"))

number_copy = number

length = len(str(number))

sum = 0

while number !=0:

    digit = number % 10

    exponent = digit ** length

    sum = sum + exponent

    number = number // 10

if number_copy == sum:

    print("Armstrong number")

else:

    print("not armstrong number")



