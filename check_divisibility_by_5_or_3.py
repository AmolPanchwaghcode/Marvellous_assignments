

#Write a program which accepts one number and checks whether it is divisible by 3 and

##Input: 15
##Output: Divisible by 3 and 5


def check_divisibility(num):
    if num % 3 == 0 and num % 5 == 0:
        return "Divisible by 3 and 5"
    elif num % 3 == 0:
        return "Divisible by 3"
    elif num % 5 == 0:
        return "Divisible by 5"
    else:
        return "Not divisible by 3 or 5"

def main():
    num = int(input("Enter a number: "))
    result = check_divisibility(num)
    print(result)

if __name__ == "__main__":
    main()  