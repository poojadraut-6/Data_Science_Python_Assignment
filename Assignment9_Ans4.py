def Square(No1):
    return No1*No1*No1

def main():
    Value1 = int(input("Please provide Number : "))
    Result = Square(Value1)
    print("Cube Number is : ",Result)

if (__name__ == "__main__"):
    main()