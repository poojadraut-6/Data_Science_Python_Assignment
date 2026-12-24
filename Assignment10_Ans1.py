def Multi_Table(No1):
    List = list()
    Count = 1
    for i in range(1,11,1):
        List.append(No1*Count)
        Count = Count +1
    return List

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Multi_Table(Value1)
    print("Multiplication Table",Result)

if (__name__ == "__main__"):
    main()