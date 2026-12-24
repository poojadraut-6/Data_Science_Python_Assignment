
result = lambda a:(a%5 == 0)

def main():
    Value1 = int(input("Please provide Number : "))
    Output = result(Value1)
    if(Output): 
        print("Number is divisible by 5")
    else:
        print("Number is not divisible by 5")

if (__name__ == "__main__"):
    main()