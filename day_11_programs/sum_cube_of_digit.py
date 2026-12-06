

number = int(input("enter number"))

total = 0

while number!=0:

    digit = number % 10

    exponent= digit**3

    total = total + exponent

    number = number // 10

print(total)