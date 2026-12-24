def Summation(No1):
    Sum = No1*(No1+1)/2
    return Sum

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Summation(Value1)
    print("Summation is",Result)

if (__name__ == "__main__"):
    main()