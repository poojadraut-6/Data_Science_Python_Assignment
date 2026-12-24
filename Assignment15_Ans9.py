import functools

addition = lambda A,B : A*B

def main():
    Data = list()

    len = int(input("Enter how many numbers you want to enter : "))
    print("Enter the elements : ")

    for i in range(len):
        No = int(input("Enter next nunmber : "))
        Data.append(No)

    Rdata = functools.reduce(addition,Data)
    print("Multiplication is",Rdata)

if(__name__ == "__main__"):
    main()
