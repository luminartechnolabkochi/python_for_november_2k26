

arr =[10,11,12,10,11,13,14,15]

# duplicate numbers
# {10:2,11:2,12:1,13:1,14:1,15:1}

number_count = {}


for num in arr:

    number_count[num]= arr.count(num)


for k,v in number_count.items():

    if v>1:
        print(k)




