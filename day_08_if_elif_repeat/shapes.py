# input signal as either red,green,yellow
# dsiaply stop if signal is red 
# dsiaply GO if signal is green 
# dsiaply WAIT if signal is yellow 
# dsiaply invalid signal for invalid 
# match case


signal = input("enter signal")

match signal:

    case "red":
        print("STOP")
    
    case "green":
        print("GO")
    
    case "yellow":

        print("WAIT")

    case _:

        print("invalid signal")
