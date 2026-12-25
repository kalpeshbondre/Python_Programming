from functools import reduce

###############################################################################
#
# Function Name : AddElements
# Description   : Accepts a list of numbers and returns the addition of all elements
# Input         : List of integers
# Output        : Integer
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

AddElements = lambda A,B: A+B

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5]
    print("Input Data : ", Data)

    RData = reduce(AddElements, Data)
    print("Data after reduce : ", RData)

if __name__ == "__main__":
    main()

################################################################
