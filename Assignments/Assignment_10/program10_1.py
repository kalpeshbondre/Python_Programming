################################################################
#
#   Function Name   :   DisplayTable
#   Description     :   Prints the multiplication table of a given number.
#   Input           :   Integer
#   Output          :   None
#   Date            :   22/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplayTable(iNo):
    iCnt = 0

    for iCnt in range(1,11):
        print(iNo*iCnt)

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0

    iValue = int(input("Enter the Number : "))

    DisplayTable(iValue)

if __name__ == "__main__":
    main()

################################################################
