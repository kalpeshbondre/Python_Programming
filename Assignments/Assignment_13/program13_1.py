################################################################
#
#   Function Name   :   CalculateRectangleArea
#   Description     :   Returns the area of a rectangle.
#   Input           :   Integer, Integer
#   Output          :   Integer
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CalculateRectangleArea(iNo1,iNo2):
    return iNo1*iNo2

###############################################################################
#
#   Main Entry Point Function 
#
###############################################################################

def main():
    iValue1 = 0
    iValue2 = 0
    iRet = 0

    iValue1 = int(input("Enter the Length : "))
    iValue2 = int(input("Enter the width  : "))

    if((iValue1 <= 0) or (iValue2 <= 0.0)):
        print("Error : Length and width must be positive numbers.")
        return

    iRet = CalculateRectangleArea(iValue1,iValue2)

    print("Area of the rectangle : %d "%(iRet))

if __name__ == "__main__":
    main()

###############################################################################