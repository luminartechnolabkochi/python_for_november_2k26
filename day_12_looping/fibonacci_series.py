

"""

set prev as 0

set cur as 1

repeat for i from 1 to 10

    calculate next as prev + cur
    display next
    update prev as cur
    update cur as next
"""


prev = 0

cur =  1

print(prev,end=",")
print(cur,end=",")

for i in range(1,11):

    next = prev+cur

    if i==10:
        print(next)
    else:
        print(next,end=",")

    # prev = cur

    # cur = next

    (prev,cur)=(cur,next)



