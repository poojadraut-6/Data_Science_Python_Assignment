from MathemticsFunctions import Addition,Subtraction,Division,Multiplication
        
def main():
    Value1 = int(input("Please provide First Number : "))
    Value2 = int(input("Please provide Second Number : "))

    Result = Addition(Value1,Value2)
    print("Addition is",Result)

    Result = Subtraction(Value1,Value2)
    print("Subtraction is",Result)

    Result = Multiplication(Value1,Value2)
    print("Multiplication is",Result)

    Result = Division(Value1,Value2)
    print("Division is",Result)



if (__name__ == "__main__"):
    main()