from MathemticsFunctions import circle_area

def main():
    Value1 = int(input("Please provide radius : "))
    Result = circle_area(Value1)
    print("Area is ",Result)

if (__name__ == "__main__"):
    main()