################################################################
#
#   Function Name   :   Cube
#   Description     :   Returns the Cube of the Number.
#   Input           :   Integer
#   Output          :   Integer
#   Date            :   22/12/26
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Cube(iNo):
    return iNo*iNo*iNo

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    iRet = 0
    
    iValue = int(input("Enter the Number : "))

    iRet = Cube(iValue)

    print("Cube of the %d is : %d" % (iValue, iRet))

if __name__ == "__main__":
    main()

################################################################
