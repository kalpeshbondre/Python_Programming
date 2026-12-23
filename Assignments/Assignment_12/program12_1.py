################################################################
#
#   Function Name   :   ChkVowels
#   Description     :   Check the Character is Vowel or Consonant
#   Input           :   Chr
#   Output          :   Boolean
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def ChkVowels(cChar):

    if(cChar == 'A' or cChar == 'E' or cChar == 'I' or cChar == 'O' or cChar == 'U' or
       cChar == 'a' or cChar == 'e' or cChar == 'i' or cChar == 'o' or cChar == 'u'):
        return True
    else:
        return False
    
################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    cValue = '\0'
    bRet = False

    cValue = input("Enter the Character : ")

    bRet = ChkVowels(cValue)

    if(bRet == True):
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()

################################################################
