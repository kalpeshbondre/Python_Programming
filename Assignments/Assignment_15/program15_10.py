###############################################################################
#
# Function Name : CountEvens
# Description   : Accepts a list of numbers and returns the count of even numbers
# Input         : List of integers
# Output        : Integer
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

CountEvens = lambda No: (No % 2) == 0

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5, 6]
    print("Input Data : ", Data)

    FData = list(filter(CountEvens, Data))
    print("Count of even numbers : ", len(FData))

if __name__ == "__main__":
    main()

################################################################
