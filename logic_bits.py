# I got help lots of help on this one from AI
# logic_bits.py

print("=== LOGICAL OPERATORS (Whole Truths) ===")
# Get boolean inputs from the user
in1 = input("Enter first boolean (True/False or 1/0): ").strip().lower()
in2 = input("Enter second boolean (True/False or 1/0): ").strip().lower()

# Parse inputs into actual Python booleans
b1 = in1 in ['true', '1', 't', 'yes']
b2 = in2 in ['true', '1', 't', 'yes']

print(f"\nParsed inputs: A = {b1}, B = {b2}")
print(f"A and B : {b1 and b2}")  # True only if BOTH are True
print(f"A or B  : {b1 or b2}")   # True if AT LEAST ONE is True
print(f"not A   : {not b1}")     # Opposite of A
print(f"not B   : {not b2}")     # Opposite of B


print("\n" + "=" * 40 + "\n")

print("=== BITWISE OPERATORS (Raw Binary Data) ===")
# Define two small integers
x = 5  # Binary: 0101
y = 3  # Binary: 0011

print(f"x = {x} (binary: {bin(x)})")
print(f"y = {y} (binary: {bin(y)})")
print("-" * 30)

# Bitwise AND: 1 only if both bits are 1
print(f"x & y  (AND)   : {x & y} (binary: {bin(x & y)})")

# Bitwise OR: 1 if at least one bit is 1
print(f"x | y  (OR)    : {x | y} (binary: {bin(x | y)})")

# Bitwise XOR: 1 only if bits are different
print(f"x ^ y  (XOR)   : {x ^ y} (binary: {bin(x ^ y)})")

# Bitwise NOT: Inverts all bits (Note: Python uses two's complement, so it returns a negative number)
print(f"~x     (NOT)   : {~x} (binary: {bin(~x)})")

# Bitwise Left Shift: Shifts bits to the left, adding 0s on the right (equivalent to multiplying by 2)
print(f"x << 1 (Left)  : {x << 1} (binary: {bin(x << 1)})")

# Bitwise Right Shift: Shifts bits to the right, dropping bits on the right (equivalent to integer division by 2)
print(f"x >> 1 (Right) : {x >> 1} (binary: {bin(x >> 1)})")