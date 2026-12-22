################################################################
#
#   Function Name   :   Square
#   Description     :   Returns the Square of the Number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   22/12/26
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Square(iNo):
    return iNo*iNo

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0
    
    iValue = int(input("Enter the Number : "))

    iRet = Square(iValue)

    print("Square of the %d is : %d" % (iValue, iRet))

if __name__ == "__main__":
    main()

################################################################
