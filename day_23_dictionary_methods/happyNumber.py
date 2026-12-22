
arr =[1,2,2,2,3,3,3,4,4,5,1]
# happy number

number_count ={}


for num in arr:

    number_count[num]=arr.count(num)


for k,v in number_count.items():

    if k==v:

        print(k,"is happy number")

        