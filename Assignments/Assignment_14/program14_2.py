################################################################
#
#   Function Name   :   CalculateCube
#   Description     :   Lambda function that returns cube of a number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

CalculateCube = lambda iNo: iNo*iNo*iNo

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter the Number : "))

    iRet = CalculateCube(iValue)

    print("Cube of %d : %d "%(iValue,iRet))


if __name__ == "__main__":
    main()
################################################################