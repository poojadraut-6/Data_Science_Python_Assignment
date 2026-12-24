import functools

Square =  lambda no : no*no


def main():
    Data = list()

    len = int(input("Enter how many numbers you want to enter : "))
    print("Enter the elements : ")

    for i in range(len):
        No = int(input("Enter next nunmber : "))
        Data.append(No)

    Mdata = list(map(Square,Data))
    print("Data after Mapping : ",Mdata)
 

if(__name__ == "__main__"):
    main()
