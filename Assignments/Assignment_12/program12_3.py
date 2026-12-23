################################################################
#
#   Function Name   :   CalculateArithmetic
#   Description     :   Returns addition, subtraction, multiplication, 
#                       and division of two numbers.
#   Input           :   Integer, Integer
#   Output          :   Integer, Integer, Integer, Float / None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def CalculateArithmetic(iNo1,iNo2):
    iAdd = 0
    iSub = 0
    iMul = 0
    fDivi = None

    iAdd = iNo1 + iNo2
    iSub = iNo1 - iNo2
    iMul = iNo1*iNo2

    if(iNo2 != 0 ):
        fDivi = iNo1/iNo2

    return iAdd,iSub,iMul,fDivi

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    iValue1 = 0
    iValue2 = 0

    iAddRet = 0
    iSubRet = 0
    iMulRet = 0
    fDiviRet = None

    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the second Number : "))

    iAddRet,iSubRet,iMulRet,fDiviRet = CalculateArithmetic(iValue1,iValue2)

    print("Addition of Number : ",iAddRet)
    print("Substraction of Number : ",iSubRet)
    print("Multiplication of Number : ",iMulRet)
    
    if(fDiviRet != None):
        print("Division of Number : ", fDiviRet)
    else:
        print("Division is not possible.")


if __name__ == "__main__":
    main()

################################################################
