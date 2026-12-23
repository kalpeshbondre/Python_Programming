################################################################
#
#   Function Name   :   DisplaySequence
#   Description     :   Prints numbers from 1 up to N.
#   Input           :   Integer
#   Output          :   None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplaySequence(iNo):
    iCnt = 0

    if(iNo <= 0):
        print("Error : Please enter a positive integer greater than 0.")
        return

    for iCnt in range(1, iNo + 1):
        print(iCnt)
    print()


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0

    iValue = int(input("Enter the Number : "))

    DisplaySequence(iValue)

if __name__ == "__main__":
    main()

################################################################
