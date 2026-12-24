def Reminder (a,b):
    Result = 0
    Result = a*b
    print("Function has two parameters for multiplication.")
    return Result

def Message():
    print("This Function has no parameters.")
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))
    Result = No1 * No2
    print("This multiplication done after taking input inside function and not paratameters",Result)  

def main():
    value1 = int(input("Enter first number :"))
    value2 = int(input("Enter second number :"))
    
    Ans = Reminder(value1,value2)
    print("Multiplication is",Ans)

    Message()

if __name__ == "__main__":
    main()
