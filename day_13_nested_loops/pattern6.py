

for row in range(1,6):

    for col in range(1,6):

        if row==1 or row==5 or row+col==6:

            print("*",end=" ")

        else:

            print(" ",end=" ")

    print()