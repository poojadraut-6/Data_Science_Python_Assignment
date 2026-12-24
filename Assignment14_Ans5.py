
result = lambda a:(a%2 == 0)

def main():
    Value1 = int(input("Please provide Number : "))
    Output = result(Value1)
    if(Output): 
        print("Number is Even")
    else:
        print("Number is odd")

if (__name__ == "__main__"):
    main()