################################################################
#
#   Function Name   :   CalculateSquare
#   Description     :   Lambda function that returns square of a number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

CalculateSquare = lambda iNo: iNo*iNo

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the Number : "))

    iRet = CalculateSquare(iValue)

    print("Square of %d : %d "%(iValue,iRet))


if __name__ == "__main__":
    main()
################################################################