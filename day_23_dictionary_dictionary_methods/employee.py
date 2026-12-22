# id,name,department,salary

employee={"id":120,"name":"smith","department":"hr","salary":67000}


# add new key as exp and value as 5

employee["exp"]=5

print(employee)

# update salary as cur salary + 5000 // update

employee["salary"]+=5000

print(employee)

# update department as qa

employee["department"]="qa"

print(employee)

#q1 create a dictionary student roll,name,course,year,total

#q2 add email as key and student@gmail.com as value

#q3 update total as current total + 20

#q4 update student course as bca

if("salary" in employee):
    print("yes")

else:
    print("no")
