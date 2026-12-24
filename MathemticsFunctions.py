def Reminder (a,b):
    Result = 0
    Result = a%b
    return Result

def Multiplication (a,b):
    Result = 0
    Result = a*b
    return Result

def Grestest_No(No1,No2):
    if(No1>No2):
        return No1
    elif (No2>No1):
        return No2
    else:
        return "Same"

def Square(No1):
    return No1*No1

def Table_Numbers(No1):
    List = list()
    Count = 1
    for i in range(1,11,1):
        List.append(No1*Count)
        Count = Count +1
    return List

def Sum_Till_No(No1):
    Sum = No1*(No1+1)/2
    return Sum

def Factorial(No1):
    Count = 1
    Factor = 1
    Limit = No1 +1
    for i in range(1,Limit,1):
        Factor = Factor * Count
        Count = Count + 1
    return Factor

def Even_No(No1):
    Output_List = list()
    Factor = 0
    Limit = No1 +1
    for i in range(1,Limit,1):
        if(Factor%2 == 0):
            Output_List.append(Factor)
            Factor = Factor + 1
        else:
            Factor = Factor + 1
    return Output_List

def Odd_Nos(No1):
    Output_List = list()
    Factor = 1
    Limit = No1 +1
    for i in range(1,Limit,1):
        if(Factor%2 == 0):
            Factor = Factor + 1
        else:
            Output_List.append(Factor)
            Factor = Factor + 1
    return Output_List

def Prime_Number(No1):
    Factor = 2
    for i in range(2,No1,1):
        if(No1 % Factor == 0):
            return "Not Prime"
        else:
           Factor = Factor + 1
    return "Prime"

def Count_Digit(No1):
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return 1
    while (No1>0):
        Result = Result + 1
        No1 = No1 // 10
    return Result


def Sum_Digit(No1):
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return No1
    while (No1>0):
        Result = Result + (No1%10)
        No1 = No1 // 10
    return Result


def Revert_No(No1):
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return No1
    while (No1>0):
        Result = Result * 10
        Result = Result + (No1 % 10)
        No1 = No1 // 10
    return Result

def Palindrome(No1):
    Original_No = No1
    Result = 0
    No1 = abs(No1)
    if No1 < 10:
        return No1
    while (No1>0):
        Result = Result * 10
        Result = Result + (No1 % 10)
        No1 = No1 // 10
    if (Result == Original_No):
        return "Palindrome"
    return "Not Palindrome"


def Factor_Nos(No1):
    list_factor = list()
    list_factor.append(1)
    limit = No1 + 1
    Counter = 2
    for i in range(2,limit,1):
        if((No1 % Counter) == 0):
            list_factor.append(Counter)
            Counter = Counter + 1
        else:
            Counter = Counter + 1
    return list_factor

def Addition (a,b):
    Result = 0
    Result = a+b
    return Result

def Subtraction (a,b):
    Result = 0
    Result = a-b
    return Result

def Division (a,b):
    Result = 0
    Result = a/b
    return Result

def No_list (a):
    No_list = list()
    a = abs(a)
    Counter = 1
    Limit = a + 1
    for i in range(1,Limit,1):
        No_list.append(Counter)
        Counter = Counter + 1
    return No_list

def Reverse_No_list (a):
    No_list = list()
    a = abs(a)
    Counter = a
    Limit = a + 1
    for i in range(1,Limit,1):
        No_list.append(Counter)
        Counter = Counter - 1
    return No_list

def rectangle_area (width,length):
    area = width * length
    return area

def circle_area (radius):
    area = 3.14159 * radius * radius
    return area


def list_addition(List_ex):
    sum = 0
    for no in List_ex:
        sum = sum + no
    return sum

def Binary_No(No1):
    limit = No1 + 1
    Result = ""
    while(No1 > 0):
        Result = str(No1 % 2) + Result
        No1 = No1 // 2
    return Result
