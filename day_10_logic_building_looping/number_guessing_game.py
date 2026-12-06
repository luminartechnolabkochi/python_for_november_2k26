from random import randint

random_number = randint(1,10)

while(True):

    number = int(input("guess the number"))

    if number == random_number:

        print("you have won!!!!")
        
        break
    else:
        print("your prediction went wrong try again")

    

