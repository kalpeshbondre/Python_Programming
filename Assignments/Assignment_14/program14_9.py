################################################################
#
#   Function Name   :   Multiplication
#   Description     :   Lambda function that returns Multiplication of two numbers.
#   Input           :   Integer, Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

Multiplication = lambda iNo1,iNo2 : iNo1*iNo2

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue1 = 0
    iValue2 = 0
    iRet = 0

    iValue1 = int(input("Enter the First Number : "))
    iValue2 = int(input("Enter the Second Number : "))

    iRet = Multiplication(iValue1, iValue2)

    print("Multiplication of Number is : %d "%(iRet))


if __name__ == "__main__":
    main()
################################################################