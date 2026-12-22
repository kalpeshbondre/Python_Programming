################################################################
#
#   Function Name   :   Divisible
#   Description     :   Checks the Number is Divisible by 3 & 5.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   22/12/26
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def Divisible(iNo):
    if((iNo % 3 == 0) and (iNo % 5 == 0)):
        return True
    else:
        return False

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue = 0
    bRet = False

    iValue = int(input("Enter the Number : "))

    bRet = Divisible(iValue)

    if(bRet == True):
        print("The %d is Divisible by 3 & 5" % (iValue))
    else:
        print("The %d is not Divisible by 3 & 5" % (iValue))

if __name__ == "__main__":
    main()

################################################################
