

 #Write a program which accepts one number and prints all even numbers till that
#number.

from py_compile import main


def print_even_numbers(n):
    for i in range(2, n + 1, 2):
        print(i, end=" ")
    print()  # for a new line after printing all even numbers


def main():
    n = int(input("Enter a number: "))
    print_even_numbers(n)   


if __name__ == "__main__":
    main()