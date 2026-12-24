import functools

checkeven = lambda no : (no%2 == 0)

def main():
    Data = list()

    len = int(input("Enter how many numbers you want to enter : "))
    print("Enter the elements : ")

    for i in range(len):
        No = int(input("Enter next nunmber : "))
        Data.append(No)

    Fdata = list(filter(checkeven,Data))   
    print("Even Numbers Data after Filter : ",Fdata)

if(__name__ == "__main__"):
    main()
