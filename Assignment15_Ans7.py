import functools

checklength = lambda s : s if (len(s) > 5) else ''

def main():
    Data = list()

    size = int(input("Enter how many strings you want to enter : "))
    print("Enter the elements : ")

    for i in range(size):
        text = input("Enter next string : ")
        Data.append(text)

    Mdata = list(map(checklength, Data))
    print("Data after Mapping : ", Mdata)
 

if(__name__ == "__main__"):
    main()
