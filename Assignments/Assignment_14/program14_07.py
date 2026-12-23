################################################################
#
#   Function Name   :   CheckDivisibleByFive
#   Description     :   Lambda function that returns True if divisible by 5.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

CheckDivisibleByFive = lambda iNo : iNo % 5 == 0

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter the Number : "))
    

    bRet = CheckDivisibleByFive(iValue)

    if(bRet == True):
        print("%d is Divisible by 5"%(iValue))
    else:
        print("%d is not Divisible by 5"%(iValue))


if __name__ == "__main__":
    main()
################################################################