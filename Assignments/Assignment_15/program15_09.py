from functools import reduce

###############################################################################
#
# Function Name : MultiplyElements
# Description   : Accepts a list of numbers and returns the product of all elements
# Input         : List of integers
# Output        : Integer
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

MultiplyElements = lambda A, B: A * B

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5]
    print("Input Data : ", Data)

    RData = reduce(MultiplyElements, Data)
    print("Data after reduce : ", RData)

if __name__ == "__main__":
    main()

################################################################
