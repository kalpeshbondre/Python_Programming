################################################################
#
#   Function Name   :   CalculateDigitSum
#   Description     :   Returns the sum of all digits in a given number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CountDigitSum(iNo):
    iSum= 0
    iDigit = 0

    if(iNo < 0):
        iNo = -iNo

    if(iNo == 0):
        return 1

    while(iNo > 0):
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    return iSum


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the number : "))

    iRet = CountDigitSum(iValue)

    print(f"Sum of digits is : {iRet}")

if __name__ == "__main__":
    main()

################################################################
