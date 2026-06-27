

#4. Write a program which accepts one number and prints cube of that number.


def cube(num):
    return num ** 3 


def main():
    num = int(input("Enter a number: "))
    result = cube(num)
    print("The cube of number is, ", result)


if __name__ == "__main__":
    main()