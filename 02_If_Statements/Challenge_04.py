'''Ask the user to enter favorite colour if they "red" ,"RED" or "Red display the message "i like red too " otherwise display the message "i dont'n like [colour], i prefer red" '''

colour = input("Type in your favorite colour: ")
if colour == "red" or colour == "RED" or colour == "Red":
    print("I like red too")
else :
    print("I dont'n like colour, i prefer red")