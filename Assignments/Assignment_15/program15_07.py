###############################################################################
#
# Function Name : FilterStrings
# Description   : Accepts a list of strings and returns strings having length greater than 5
# Input         : List of strings
# Output        : List of strings
# Author        : Kalpesh Balappa Bondre
# Date          : 25/12/2026
#
###############################################################################

FilterStrings = lambda Str: len(Str) > 5

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = ["apple", "banana", "cherry", "kiwi", "mango"]
    print("Input Data : ", Data)

    FData = list(filter(FilterStrings, Data))
    print("Data after filter : ", FData)

if __name__ == "__main__":
    main()

################################################################
