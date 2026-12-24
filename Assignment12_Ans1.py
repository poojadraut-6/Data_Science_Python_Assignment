def Check(No1):
    if(No1.lower() == "a" or No1.lower() == "e" or No1.lower() == "i" or No1.lower() == "o" or No1.lower() == "u"):
        return "Vowel"
    return "Consonant"

        
def main():
    Value1 = input("Please provide character : ")
    Result = Check(Value1)
    print("Character is ",Result)

if (__name__ == "__main__"):
    main()