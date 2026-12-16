
exepenses =[12000,13000,14000,15000,16000,14000]


# total_expense = 0

# for i in range(0,len(exepenses)):

#     total_expense = total_expense + exepenses[i]

# print(total_expense)

# highest_exp  = exepenses[0]

# for i in range(1,len(exepenses)):

#     cur_exp = exepenses[i]

#     if cur_exp > highest_exp:

#         highest_exp = cur_exp

# print("highest expense",highest_exp)


smallest_exp = exepenses[0]

for i in range(0,len(exepenses)):

    cur_exp = exepenses[i]

    if cur_exp<smallest_exp:

        smallest_exp = cur_exp
print(smallest_exp)

