################################################################
#
#   Function Name   :   DisplayBinary
#   Description     :   Prints the binary equivalent of a non-negative integer.
#   Input           :   Integer
#   Output          :   None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplayBinary(iNo):
    sBinary = ""
    iRem = 0

    while(iNo != 0):
        iRem = iNo % 2
        sBinary = str(iRem) + sBinary
        iNo = iNo // 2

    print("Binary equivalent is : %s"%(sBinary))

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0

    iValue = int(input("Enter the Number :"))

    DisplayBinary(iValue)

if __name__ == "__main__":
    main()
################################################################