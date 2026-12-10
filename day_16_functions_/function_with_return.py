

def add(n1,n2):

    result = n1+n2

    return result

addition_result=add(10,20)

print(addition_result)


def product(n1,n2):

    result = n1*n2

    return result


res=product(10,3)

print(res)








def gcd_of_two(n1,n2):

    gcd = 1

    min_num = min(n1,n2)

    for i in range(1,min_num+1):

        if n1%i==0 and n2%i==0:

            gcd = i

    return gcd


num1 = int(input("enter number1"))
num2 = int(input("enter number2"))

lcm = num1*num2 / gcd_of_two(num1,num2)

print(lcm)