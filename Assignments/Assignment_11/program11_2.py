################################################################
#
#   Function Name   :   CountDigits
#   Description     :   Counts total digits present in a given number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CountDigits(iNo):
    iCount = 0

    if(iNo < 0):
        iNo = -iNo

    if(iNo == 0):
        return 1

    while(iNo > 0):
        iCount = iCount + 1
        iNo = iNo // 10

    return iCount


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the number : "))

    iRet = CountDigits(iValue)

    print(f"Count of digits is : {iRet}")


if __name__ == "__main__":
    main()

################################################################
