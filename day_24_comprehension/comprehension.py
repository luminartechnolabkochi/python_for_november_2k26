"""
easy way for creating list|set|dictionary from a sequence


result = [ return_value iteration condition]

arr=[2,4,5,6,7]

add_five= [num+5 for num in arr]
"""

arr=[2,3,4,5,6,7,8]

squares = [num**2 for num in arr]

print(squares)


cubes = [num**3 for num in arr]

print(cubes)