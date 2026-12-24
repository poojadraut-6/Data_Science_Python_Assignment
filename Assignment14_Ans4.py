
result = lambda a,b:(a<b)

def main():
    Value1 = int(input("Please provide first Number : "))
    Value2 = int(input("Please provide second Number : "))

    Output = result(Value1,Value2)
    if(Output): 
        print("Highest value is",Value1)
    else:
        print("Highest value is",Value2)

if (__name__ == "__main__"):
    main()