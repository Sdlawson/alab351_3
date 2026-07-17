total = 0 # Empty variable to hold the sum of even numbers

for num in range(50):
    if num % 2 == 0: # Looking for even numbers only
        total += num # Add to total
print(f"The sum of even numbers from 1 to 50 is: {total}")


total = 0
num = 0  # Initialize your counter

while num < 50:      # Set the condition
    if num % 2 == 0: # Check if it's even
        total += num # Add to total if it is
    
    num += 1         # Increment the counter

print(f"The sum of even numbers  1 to 50 using while loop is: {total}")