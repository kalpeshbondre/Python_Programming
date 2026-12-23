################################################################
#
#   Function Name   :   Factor
#   Description     :   Prints all positive factors of a given number.
#   Input           :   Integer
#   Output          :   None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Factor(iNo):
    iCnt = 0

    if(iNo < 0):
        return

    if(iNo == 0):
        print("Error : Factors of 0 are undefined.")
        return

    for iCnt in range(1,iNo+1,1):
        if((iNo % iCnt) == 0):
            print(iCnt)

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0

    iValue = int(input("Enter the Number : "))

    Factor(iValue)


if __name__ == "__main__":
    main()

################################################################
