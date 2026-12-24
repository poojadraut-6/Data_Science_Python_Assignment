import functools

checkeven = lambda no : 1 if (no % 2 == 0) else 0
addition = lambda A, B : A + B

def main():
    Data = list()

    size = int(input("Enter how many numbers you want to enter : "))
    print("Enter the elements : ")

    for i in range(size):
        No = int(input("Enter next number : "))
        Data.append(No)

    Mdata = list(map(checkeven, Data))
    print("Data after Mapping : ", Mdata)
 
    Rdata = functools.reduce(addition, Mdata, 0)
    print("Count of even numbers after reduce : ", Rdata)

if(__name__ == "__main__"):
    main()
