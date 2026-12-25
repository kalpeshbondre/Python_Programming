###############################################################################
#
# Function Name : Odd
# Description   : Accepts a list of numbers and returns a list of odd numbers
# Input         : List of integers
# Output        : List of integers
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

Odd = lambda No : No % 2 != 0

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5]
    print("Input Data : ", Data)

    FData = list(filter(Odd, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()

################################################################
