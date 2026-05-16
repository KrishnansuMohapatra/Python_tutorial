
# ---------------------------------------------------
# Implicit Type Casting
# Python automatically converts smaller data types
# into larger compatible data types.
# ---------------------------------------------------

print("=== Implicit Type Casting ===")
int_nums = 10
float_num = 5.5
result = int_nums + float_num

print("Integer Value:",int_nums )
print("Floating Value:",float_num )
print('Result',result)
print('Type of Result',type(result))

print("\n")

# ---------------------------------------------------
# Explicit Type Casting
# User manually converts data types using functions.
# ---------------------------------------------------

print("=== Explicit Type Casting ===")
num_str="10"
converted_int=int(num_str)
print("Original Value:",num_str)
print("Original type:",type(num_str))
print("Converted Value:",converted_int)
print("Converted type:",type(converted_int))

print("\n")

# Float to Integer
float_value = 9.99
int_value = int(float_value)

print("Float Value    :", float_value)
print("Converted Int  :", int_value)

print("\n")

# ---------------------------------------------------
# Special Case : Boolean Conversion
# ---------------------------------------------------
print("=== Boolean Conversion ===")

# String to Boolean
bool1 = bool("Hello")     # Non-empty string → True
bool2 = bool("")          # Empty string → False

print("String 'Hello' → Boolean:", bool1)
print("String '' → Boolean:", bool2)

# Integer to Boolean
bool3 = bool(10)         # Non-zero → True
bool4 = bool(0)          # Zero → False

print("Integer 10 → Boolean:", bool3)
print("Integer 0 → Boolean:", bool4)

print("\n")

# ---------------------------------------------------
# String to Float
# ---------------------------------------------------
print("=== String to Float ===")
str_float = "45.67"

converted_float = float(str_float)

print("String Value:", str_float)
print("Converted Float:", converted_float)