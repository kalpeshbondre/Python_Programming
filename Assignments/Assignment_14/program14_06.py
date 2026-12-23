################################################################
#
#   Function Name   :   CheckOdd
#   Description     :   Lambda function that returns True if number is Odd.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

CheckOdd = lambda iNo: iNo % 2 != 0

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter the Number : "))
    

    bRet = CheckOdd(iValue)

    if(bRet == True):
        print("%d is Odd"%(iValue))
    else:
        print("%d is Even"%(iValue))


if __name__ == "__main__":
    main()
################################################################