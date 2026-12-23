################################################################
#
#   Function Name   :   CheckEven
#   Description     :   Lambda function that returns True if number is even.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

CheckEven = lambda iNo: iNo % 2 == 0

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter the Number : "))
    

    bRet = CheckEven(iValue)

    if(bRet == True):
        print("%d is Even"%(iValue))
    else:
        print("%d is Odd"%(iValue))


if __name__ == "__main__":
    main()
################################################################