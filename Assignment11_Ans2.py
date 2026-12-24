def Count_Digit(No1):
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return 1
    while (No1>0):
        Result = Result + 1
        No1 = No1 // 10
    return Result

        
def main():
    Value1 = int(input("Please provide Number : "))
    Result = Count_Digit(Value1)
    print("Digit in Number is",Result)

if (__name__ == "__main__"):
    main()