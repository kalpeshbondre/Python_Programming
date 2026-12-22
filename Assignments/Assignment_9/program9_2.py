################################################################
#
#   Function Name   :   ChkGreater
#   Description     :   Displays a Greater Number.
#   Input           :   Integer,Integer
#   Output          :   Displays the greater number.
#   Date            :   22/12/26
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def ChkGreater(iNo1, iNo2):
    if(iNo1 > iNo2):
        print("10 is greater than 20")
    else:
        print("20 is greater than 10")

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    ChkGreater(10,20)

if __name__ == "__main__":
    main()

################################################################