# gcd


def gcd(num1,num2):

    hcf=1

    min_num = min(num1,num2)

    for i in range(1,min_num+1):

        if num1 % i ==0 and num2%i==0:

            hcf = i

    return hcf



result=gcd(16,24)
print(result)