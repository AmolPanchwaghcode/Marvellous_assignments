

#Write a program which accepts one number and prints multiplication table of that
#number.
#Input: 4
#Output:
#4 8 12 16 20 24 28 32 36 40

def multiplication_table(num):
    for i in range(1, 11):
        #print(num * i)
         print(num * i, end=" ")  # print() with end=" " to print on the same line
   ## print()  # for a new line after the table

def main():
    num = int(input("Enter a number: "))
    multiplication_table(num)

if __name__ == "__main__":
    main()  