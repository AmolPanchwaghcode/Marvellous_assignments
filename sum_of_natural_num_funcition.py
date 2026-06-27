

#Write a program which accepts one number and prints sum of first N natural numbers.


def sum_of_natural_numbers(n):
    return n * (n + 1) // 2 

def main():
    n = int(input("Enter a number: "))
    result = sum_of_natural_numbers(n)
    print("The sum of first natural numbers is:", result) 


if __name__ == "__main__":
    main()  

    