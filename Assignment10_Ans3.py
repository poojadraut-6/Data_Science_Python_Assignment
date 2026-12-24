def Factorial(No1):
    Count = 1
    Factor = 1
    Limit = No1 +1
    for i in range(1,Limit,1):
        Factor = Factor * Count
        Count = Count + 1
    return Factor

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Factorial(Value1)
    print("Factorial is",Result)

if (__name__ == "__main__"):
    main()