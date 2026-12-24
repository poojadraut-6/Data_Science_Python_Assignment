from MathemticsFunctions import list_addition,Factor_Nos

def main():
    Value1 = int(input("Please provide number : "))
    Result = Factor_Nos(Value1)
    Sum = list_addition(Result)
    reminder = Sum // Value1
    if(reminder == 2):
        print("Number is perfect")
    else:
        print("Number is not perfect")

if (__name__ == "__main__"):
    main()