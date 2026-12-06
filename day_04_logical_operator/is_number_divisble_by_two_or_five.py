# chk number is / by either  2 or 5

number = int(input("enter  number"))#8

is_divisble_by_two_or_five= number % 2 ==0 or number%5==0

print(is_divisble_by_two_or_five)