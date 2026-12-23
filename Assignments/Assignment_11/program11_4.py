################################################################
#
#   Function Name   :   ReverseNumber
#   Description     :   Returns the reverse of a given integer number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def ReverseNumber(iNo):
    iDigit = 0
    iRev = 0

    if(iNo < 0):
        iNo = -iNo

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    return iRev


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the number : "))

    iRet = ReverseNumber(iValue)

    print("Reverse number is : %d"%(iRet))


if __name__ == "__main__":
    main()

################################################################
