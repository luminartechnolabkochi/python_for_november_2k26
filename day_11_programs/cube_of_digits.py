

number = int(input("enter number"))

while number!=0:

    digit = number % 10

    exponent = digit ** 3

    print(exponent)

    number = number // 10

