

def least_common_multiple(num1,num2):

    max_num = max(num1,num2)

    step = max_num

    while True:

        if max_num%num1 ==0 and max_num%num2==0:

            print(max_num)

            break
        else:

            max_num = max_num+step

least_common_multiple(16,24)
