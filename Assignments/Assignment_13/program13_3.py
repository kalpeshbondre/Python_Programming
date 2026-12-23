################################################################
#
#   Function Name   :   CheckPerfect
#   Description     :   Checks whether a given number is a perfect number.
#   Input           :   Integer
#   Output          :   Boolean
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CheckPerfect(iNo):
    iCnt = 0
    iSum = 0

    for iCnt in range(1,iNo,1):
        if(iNo % iCnt == 0):
            iSum = iSum + iCnt

    if(iSum == iNo):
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

    if(iValue <= 0):
        print("Error : Number must be a positive number.")
        return

    bRet = CheckPerfect(iValue)

    if(bRet == True):
        print("%d Perfect Number"%(iValue))
    else:
        print("%d not a Perfect Number"%(iValue))


if __name__ == "__main__":
    main()

################################################################