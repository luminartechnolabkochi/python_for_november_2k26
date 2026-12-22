

arr =[0,2,3,-3,4,-5]

# create a new list that contain +ve numbers

positive_numbers=[num for num in arr if num>0]

print(positive_numbers)

# arr=[2,3,4,5,6,7,8,9] reuturn squares of even numbers 

arr=[2,3,4,5,6,7,8,9]

even_squares=[num**2 for num in arr if num%2==0]

print(even_squares)