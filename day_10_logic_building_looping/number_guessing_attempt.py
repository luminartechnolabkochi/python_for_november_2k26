from random import randint

random_number = randint(1,10)

for i in range(1,6):

    number = int(input("guess the number"))

    if number == random_number:

        print("yeahh !!!!")

        break
    else:
        print("prediction wrong attempt remaing",5-i)