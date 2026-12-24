def Factor_Nos(No1):
    list_factor = list()
    list_factor.append(1)
    limit = No1 + 1
    Counter = 2
    for i in range(2,limit,1):
        if((No1 % Counter) == 0):
            list_factor.append(Counter)
            Counter = Counter + 1
        else:
            Counter = Counter + 1
    return list_factor

        
def main():
    Value1 = int(input("Please provide Number : "))
    Result = Factor_Nos(Value1)
    print("Factors of Number are ",Result)

if (__name__ == "__main__"):
    main()