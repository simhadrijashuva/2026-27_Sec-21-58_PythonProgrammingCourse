# Unit-1 Task-15: Type Conversion
# Demonstrates converting between different data types in Python

# String to integer
num_str = input("Enter a whole number: ")
num_int = int(num_str)
print("Integer:", num_int, "| Type:", type(num_int).__name__)

# Integer to float
num_float = float(num_int)
print("Float:", num_float, "| Type:", type(num_float).__name__)

# Float back to integer (truncates decimal part)
back_to_int = int(num_float)
print("Back to int:", back_to_int, "| Type:", type(back_to_int).__name__)

# Number to string
num_as_str = str(num_int)
print("As string:", num_as_str, "| Type:", type(num_as_str).__name__)

# Boolean conversion
print("Bool of 0:", bool(0))
print("Bool of non-zero:", bool(num_int))