def ChkGreater(No1,No2):
    if(No1>No2):
        return No1
    elif (No2>No1):
        return No2
    else:
        return "Same"

def main():
    Value1 = int(input("Please provide First Number : "))
    Value2 = int(input("Please provide Second Number : "))
    Result = ChkGreater(Value1,Value2)
    if(Result == "Same"):
        print("Numbers are equal/Same")
    else:
        print("Highest Number is : ",Result)

if (__name__ == "__main__"):
    main()