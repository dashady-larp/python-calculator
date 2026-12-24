print("========================================================")
print("                      MY CALCULATOR                     ")
print("========================================================")

print("Enter 1 for ADDITION")
print("Enter 2 for SUBTRACTION")
print("Enter 3 for MULTIPLICATION")
print("Enter 4 for DIVISION")
print("Enter C for exit")

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

while True:

    choice= input("Choose an operation: ")

    if choice == "C" or choice == "c":
        print("Calculator closed!")
        break

    elif choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")

    else:
        while True:
            try:
                a=float(input("Enter the first number: "))
                break
            except ValueError:
                print("Please enter a valid number!")
        while True:
            try:
                b=float(input("Enter the second number: "))
                break
            except ValueError:
                 print("Please enter a valid number!")



        if choice == "1":
            result=add(a,b)
            print("Result:", result)

        elif choice == "2":
            result=subtract(a,b)
            print("Result:", result)

        elif choice == "3":
            result=multiply(a,b)
            print("Result:", result)

        elif choice == "4":
            if b == 0:
                print("ERROR:CANNOT DIVIDE BY ZERO!")
            else:
                result=divide(a,b)
                print("Result:", result)





