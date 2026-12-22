################################################################
#
#   Function Name   :   Factorial
#   Description     :   Returns the factorial of a given number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   22/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Factorial(iNo):
    iCnt = 0
    iFact = 1

    if(iNo < 0):
        return -1

    for iCnt in range(1, iNo + 1):
        iFact = iFact * iCnt

    return iFact

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the Number : "))

    iRet = Factorial(iValue)

    if(iRet == -1):
        print("Error : Factorial is not defined for negative numbers.") 
    else:   
        print("Factorial of %d natural numbers is : %d"%(iValue,iRet))

if __name__ == "__main__":
    main()

################################################################
