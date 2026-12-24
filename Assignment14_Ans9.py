
result = lambda a,b:(a*b)

def main():
    Value1 = int(input("Please provide first Number : "))
    Value2 = int(input("Please provide second Number : "))

    Output = result(Value1,Value2)
    print("Addition is",Output)

    
if (__name__ == "__main__"):
    main()