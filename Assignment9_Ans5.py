def Divisble(No1):
    if((No1%3) == 0):
        if((No1%5 == 0)):
            return "Divisible"
    else:
        return "Not Divisible"

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Divisble(Value1)
    print("Number is ",Result,"by 3 and 5")

if (__name__ == "__main__"):
    main()