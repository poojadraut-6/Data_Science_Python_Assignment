from MathemticsFunctions import rectangle_area

def main():
    Value1 = int(input("Please provide width : "))
    Value2 = int(input("Please provide length : "))

    Result = rectangle_area(width = Value1 ,length = Value2)
    print("Area is ",Result)

if (__name__ == "__main__"):
    main()