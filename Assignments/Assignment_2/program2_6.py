def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1, No2):
    Result = 0
    Result = No1*No2
    return Result

def Division(No1, No2):
    if No2 == 0:
        return "Cannot divide by zero"
    Result = No1 / No2
    return Result

def main():    

    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))

    iSum = Addition(iValue1,iValue2)
    print("Addition is:",iSum)

    iSub = Substraction(iValue1,iValue2)
    print("Subtraction is:",iSub)

    iMul = Multiplication(iValue1,iValue2)
    print("Multiplication is:",iMul)

    iDiv = Division(iValue1,iValue2)
    print("Division is:",iDiv)

if __name__ == "__main__":
    main()