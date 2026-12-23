################################################################
#
#   Function Name   :   DisplayGrade
#   Description     :   Displays the grade based on student marks.
#   Input           :   Float
#   Output          :   None
#   Date            :   23/12/2026
#   Author          :   Kalpesh Balappa Bondre
#
################################################################

def DisplayGrade(fMarks):
    
    if((fMarks < 0) or (fMarks > 100)):
        print("Error : Invalid marks. Marks must be between 0 and 100.")
        return

    if(fMarks >= 75):
        print("Grade : Distinction")
    elif(fMarks >= 60):
        print("Grade : First Class")
    elif(fMarks >= 50):
        print("Grade : Second Class")
    else:
        print("Grade : Fail")


################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    fMarks = 0.0

    fMarks = float(input("Enter marks (0 - 100) : "))

    DisplayGrade(fMarks)


if __name__ == "__main__":
    main()

################################################################
