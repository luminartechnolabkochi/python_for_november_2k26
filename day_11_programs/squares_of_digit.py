#w.a.p display cube of digits
number = int(input("enter number"))

while number!=0:

    digit = number % 10

    exponent = digit **2

    print(exponent)

    number = number // 10


