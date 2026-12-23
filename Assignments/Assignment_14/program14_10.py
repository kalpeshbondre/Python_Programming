################################################################
#
#   Function Name   :   Largest
#   Description     :   Lambda function that returns largest of three numbers.
#   Input           :   Integer, Integer, Integer
#   Output          :   Integer
#   Date            :   24/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

Largest = lambda iNo1, iNo2, iNo3 : (
    iNo1 if((iNo1 >= iNo2) and (iNo1 >= iNo3))
    else (iNo2 if(iNo2 >= iNo3) else iNo3)
)


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue1 = 0
    iValue2 = 0
    iValue3 = 0
    iRet = 0

    iValue1 = int(input("Enter first number  : "))
    iValue2 = int(input("Enter second number : "))
    iValue3 = int(input("Enter third number  : "))

    iRet = Largest(iValue1, iValue2, iValue3)

    print("Largest number is : %d "%iRet)


if __name__ == "__main__":
    main()

################################################################
