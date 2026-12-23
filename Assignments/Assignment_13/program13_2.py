################################################################
#
#   Function Name   :   CalculateCircleArea
#   Description     :   Returns the area of a circle.
#   Input           :   Float
#   Output          :   Float
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CalculateCircleArea(fRadius, PI = 3.14):
    return fRadius * fRadius * PI


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    fValue = 0.0
    fRet = 0.0

    fValue = float(input("Enter the Radius : "))

    if(fValue <= 0):
        print("Error : Radius must be a positive number.")
        return

    fRet = CalculateCircleArea(fValue)

    print("Area of the circle : %.2f" % (fRet))


if __name__ == "__main__":
    main()

################################################################