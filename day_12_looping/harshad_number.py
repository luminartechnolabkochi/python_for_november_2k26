

number = 25

number_copy = number

sum = 0

while number!=0:#25!=0 => T 2!=0 => T

    digit = number%10# 25%10=5  2%10=> 2

    sum = sum+digit

    number = number//10 # 25//10=>2 2//10=>0

if number_copy % sum ==0:

    print("harshad number")

else:

    print("not harshad")