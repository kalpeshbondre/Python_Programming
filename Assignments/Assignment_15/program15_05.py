from functools import reduce

###############################################################################
#
# Function Name : Maximum
# Description   : Accepts a list of numbers and returns the maximum element
# Input         : List of integers
# Output        : Integer
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

Maximum = lambda A, B: A if A > B else B

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5]
    print("Input Data : ", Data)

    RData = reduce(Maximum, Data)
    print("Data after reduce : ", RData)

if __name__ == "__main__":
    main()

################################################################
