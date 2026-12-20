import sys

X = input("Enter any value: ")

print("Data type:", type(X))
print("Memory address:", id(X))
print("Size in bytes:", sys.getsizeof(X))
