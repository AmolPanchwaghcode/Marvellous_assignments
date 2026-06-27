

3. #Write a program which accepts one number and prints square of that number.



def square(num):
    return num ** 2 

def main():
    num = int(input("Enter a number: "))
    result = square(num)
    print("The square of num is",result)

if __name__ == "__main__":
    main()