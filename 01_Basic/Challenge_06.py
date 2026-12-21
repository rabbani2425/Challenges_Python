'''Ask how many slices of pizza the user started with and ask how many slices they have eaten. Work out how many slices they have left and display the answer in a userfriendly format.'''


start_num = int(input("Enter the number of slices of pizza you started with: "))
end_num = int(input("Hoe manay slices have you eaten : "))

slices_left = start_num - end_num

print("You have ",slices_left,"slices remaining")