import functools

Div_3 = lambda no : (no%3 == 0) and (no%5 == 0) 
increment =  lambda no : no+1
addition = lambda A,B : A+B

def main():
    Data = list()

    len = int(input("Enter how many numbers you want to enter : "))
    print("Enter the elements : ")

    for i in range(len):
        No = int(input("Enter next nunmber : "))
        Data.append(No)

    Fdata = list(filter(Div_3,Data))   
    print("Numbers Divisible by 3 and 5",Fdata)

if(__name__ == "__main__"):
    main()
