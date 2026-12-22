################################################################
#
#   Function Name   :   DisplayEven
#   Description     :   Prints all even numbers from 1 up to N.
#   Input           :   Integer
#   Output          :   None
#   Date            :   22/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplayEven(iNo):
    iCnt = 0

    if(iNo < 0):
        return

    for iCnt in range(1, iNo + 1):
        if((iCnt % 2) == 0):
            print(iCnt)

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the Number : "))

    DisplayEven(iValue)


if __name__ == "__main__":
    main()

################################################################
