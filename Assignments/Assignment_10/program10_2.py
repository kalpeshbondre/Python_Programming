################################################################
#
#   Function Name   :   Sum
#   Description     :   Returns the sum of first N natural numbers.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   22/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Sum(iNo):
    iCnt = 0
    iSum = 0

    for iCnt in range(1,iNo+1):
        iSum = iSum + iCnt
    
    return iSum

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the Number : "))

    iRet = Sum(iValue)

    print("Sum of first %d natural numbers is : %d"%(iValue,iRet))

if __name__ == "__main__":
    main()

################################################################
