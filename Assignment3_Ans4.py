def Reminder (a,b):
    Result = 0
    Result = a%b
    print("Reminder is",Result)


def main():
    value1 = int(input("Enter first number :"))
    value2 = int(input("Enter second number :"))
    
    Ans = Reminder(value1,value2)
    print("Return value of function is",Ans)


if __name__ == "__main__":
    main()

