

python_arithmetic_operator={"+","-","*","/","//","%","**"}

js_arithmetic_operator = {"+","-","*","/","%","**"}


print(python_arithmetic_operator.isdisjoint(js_arithmetic_operator))

# common_arithmetic = python_arithmetic_operator.intersection(js_arithmetic_operator)

# print(common_arithmetic)

# all_arithmetic_operator = python_arithmetic_operator.union(js_arithmetic_operator)

# print(all_arithmetic_operator)

# python_unique_op = python_arithmetic_operator.difference(js_arithmetic_operator)

# print(python_unique_op)

# print(python_arithmetic_operator.issuperset(js_arithmetic_operator))

# print(js_arithmetic_operator.issubset(python_arithmetic_operator))



set_a ={10,20,30,40,50}

set_b = {40,60,70,80}

sym_diff = set_a.symmetric_difference(set_b)

print(sym_diff)