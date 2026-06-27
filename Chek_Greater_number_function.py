

##Write a program which contains one function ChkGreater() that accepts two numbers
##and prints the greater number.



def chkGreater(num1, num2):
    if num1 > num2:
        print("The greater number is: ", num1)
    elif num2 > num1:
        print("The greater number is: ", num2)
    else:
        print("Both numbers are equal.")   


def main():
    print("Enter first number: ")
    no1 = int(input())
    print("Enter second number: ")
    no2 = int(input())
    chkGreater(no1, no2)

if __name__ == "__main__":
    print("\n\nThis is a program to demonstrate that python is dynamically typed language. ")
    main()

