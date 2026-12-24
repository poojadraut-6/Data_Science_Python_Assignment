def Factorial(No1):
    Output_List = list()
    Factor = 0
    Limit = No1 +1
    for i in range(1,Limit,1):
        if(Factor%2 == 0):
            Output_List.append(Factor)
            Factor = Factor + 1
        else:
            Factor = Factor + 1
    return Output_List

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Factorial(Value1)
    print("Even numbers are",Result)

if (__name__ == "__main__"):
    main()