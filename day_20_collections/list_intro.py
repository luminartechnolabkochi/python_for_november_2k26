
"""
list is a collection data type , 
"""


number =[10,20,30,40]
#         0  1  2  3

number[3]=400

print(number)

# last week attendance offline=> p,onlie=>o,absent=>a

attendance=["p","o","p","p","o","p","h","h"]
#            0   1   2   3   4   5   6    7
#            i
# print(attendance[2])

# attendance[4]="p"

# print(attendance)

# for i in range(0,len(attendance)):

#     print(attendance[i])
offline_attendance_count = 0

for i in range(0,len(attendance)):

    if attendance[i]=="p":

        offline_attendance_count = offline_attendance_count+1

print(offline_attendance_count)


