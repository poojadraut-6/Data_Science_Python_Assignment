def Grade(Marks):
    if(Marks >= 75):
        return "Distinction"
    elif(Marks >= 60):
        return "First Class"
    elif(Marks >= 50):
        return "Second Class"
    else:
        return "Fail"

def main():
    Value1 = int(input("Please provide Marks : "))
    Result = Grade(Value1)
    print("Student Grade is",Result)

if (__name__ == "__main__"):
    main()