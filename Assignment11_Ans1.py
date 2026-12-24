def Prime_Number(No1):
    Factor = 2
    for i in range(2,No1,1):
        if(No1 % Factor == 0):
            return "Not Prime"
        else:
           Factor = Factor + 1
    return "Prime"

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Prime_Number(Value1)
    print("Numbers is",Result)

if (__name__ == "__main__"):
    main()