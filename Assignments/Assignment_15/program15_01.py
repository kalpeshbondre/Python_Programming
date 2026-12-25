################################################################
#
#   Function Name   : GetSquares
#   Description     : Accepts a list of numbers and returns a list of their squares
#   Input           : List of integers
#   Output          : List of integers
#   Author          : Kalpesh Balappa Bondre
#   Date            : 25/12/26
#
################################################################

Square = lambda No: No ** 2

################################################################
#
#   Main Entry Point Function
#
################################################################

def main():
    Data = [1, 2, 3, 4, 5]
    print("Input Data : ", Data)

    MData = list(map(Square, Data))
    print("Data after map : ", MData)

if __name__ == "__main__":
    main()

################################################################
