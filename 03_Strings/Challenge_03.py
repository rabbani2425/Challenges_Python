'''Ask the user to enter their first name and surname in lower case. Change the case to title case and join them together. Display the finished result'''

firstname = input("Enetr your first name in lowercase : ")

surname = input("Enetr your surname in lowercase : ")

firstname = firstname.title()

surname = surname.title()

name = firstname + " " + surname

print(name)