

arr = [10,11,12,8,17]

max_num = 0

second_max = 0


for num in set(arr):

    if num > max_num:

        second_max = max_num

        max_num = num

    elif num > second_max:

        second_max = num

print("second largest num",second_max)