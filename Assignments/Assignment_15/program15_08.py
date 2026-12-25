###############################################################################
#
# Function Name : FilterDivisible
# Description   : Accepts a list of numbers and returns numbers divisible by both 3 and 5
# Input         : List of integers
# Output        : List of integers
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

FilterDivisible = lambda No: (No % 3 == 0) and (No % 5 == 0)

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [10, 15, 20, 30, 45, 50]
    print("Input Data : ", Data)

    FData = list(filter(FilterDivisible, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()

################################################################
