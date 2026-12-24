result = lambda a,b,c:(a>b) and (b>c)
result_1 = lambda a,b,c:(b>a) and (a>c)


def main():
    Value1 = int(input("Please provide first Number : "))
    Value2 = int(input("Please provide second Number : "))
    Value3 = int(input("Please provide second Number : "))

    Output = result(Value1,Value2,Value3)
    if(Output == True):
        print("Highest number is ",Value1)
    else:
        Output =result_1(Value1,Value2,Value3)
        if(Output == True):
            print("Highest Number",Value2)
        else:
            print("Highest Number is",Value3)

    
if (__name__ == "__main__"):
    main()