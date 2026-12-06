# w.a.p display even digits of a number
# sample input1:12345
# out:4 2

# sample input2:131
# out:


number = int(input("enter number"))

while(number!=0):

    digit = number % 10

    if digit%2==0:

        print(digit)

    number = number//10