


 #Write a program which accepts one number and prints all odd numbers till that
#number.

from py_compile import main


def print_odd_numbers(n):
    for i in range(1, n + 1, 2):
        print(i, end=" ")
    print()  # for a new line after printing all odd numbers


def main():
    n = int(input("Enter a number: "))
    print_odd_numbers(n)   


if __name__ == "__main__":
    main()