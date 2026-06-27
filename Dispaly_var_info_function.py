


##Write a program to display:
##Data type
##Memory address
##Size in bytes
##of a variable entered by the user.


def display_variable_info(var):
    print("Data type of the variable is: ", type(var))
    print("Memory address of the variable is: ", id(var))
    print("Size in bytes of the variable is: ", var.__sizeof__())



print("Enter a variable value: ")
var = input()   
display_variable_info(var)