

for row in range(1,6):

    for col in range(1,10):

        if row+col ==6 or col-row==4 or row==5:

            print("*",end=" ")

        else:

            print(" ",end=" ")

    print()