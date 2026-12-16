

numbers =[1,3,12,13,14,15,16,17]

odd_list=[]

even_list=[]

for num in numbers:
    if num%2==0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("odd list",odd_list)

print("even list",even_list)