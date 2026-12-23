################################################################
#
#   Function Name   :   CheckPrime
#   Description     :   Checks whether a given number is prime or not.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CheckPrime(iNo):
    iCnt = 0

    if(iNo <= 1):
        return False

    for iCnt in range(2, iNo):
        if((iNo % iCnt) == 0):
            return False

    return True


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter the number : "))

    bRet = CheckPrime(iValue)

    if(bRet == True):
        print("Prime Number")
    else:
        print("Not a Prime Number")


if __name__ == "__main__":
    main()

################################################################
