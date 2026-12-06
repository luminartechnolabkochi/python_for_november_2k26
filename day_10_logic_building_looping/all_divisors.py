#Write a program to display all divisors of a number entered by the user.

number = int(input("enter number :")) # 8

for i in range(1,number+1):

    if number%i==0:

        print(i)