def Revert_No(No1):
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return No1
    while (No1>0):
        Result = Result * 10
        Result = Result + (No1 % 10)
        No1 = No1 // 10
    return Result

        
def main():
    Value1 = int(input("Please provide Number : "))
    Result = Revert_No(Value1)
    print("Revert Number is ",Result)

if (__name__ == "__main__"):
    main()