################################################################
#
#   Function Name   :   DisplayReverseSequence
#   Description     :   Prints numbers from N down to 1 in reverse order.
#   Input           :   Integer
#   Output          :   None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplayReverseSequence(iNo):
    iCnt = 0

    if(iNo <= 0):
        print("Error : Please enter a positive integer greater than 0.")
        return

    for iCnt in range(iNo,0,-1):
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

    DisplayReverseSequence(iValue)

if __name__ == "__main__":
    main()

################################################################
