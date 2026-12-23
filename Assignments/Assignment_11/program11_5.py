################################################################
#
#   Function Name   :   CheckPalindrome
#   Description     :   Checks whether a given number is palindrome or not.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CheckPalindrome(iNo):
    iDigit = 0
    iRev = 0
    iTemp = 0

    iTemp = iNo

    if(iNo < 0):
        iNo = -iNo

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    if(iRev == iTemp):
        return True
    else:
        return False


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = 0

    iValue = int(input("Enter the number : "))

    bRet = CheckPalindrome(iValue)

    if(bRet == True):
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()

################################################################
