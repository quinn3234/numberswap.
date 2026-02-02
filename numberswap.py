print("=== Number Swap Game ===")
print("Tiya mixed up three numbers! Help her fix them.\n")

# Step 1: Take the three swapped numbers
a = input("Enter value in position 1: ")
b = input("Enter value in position 2: ")
c = input("Enter value in position 3: ")

print("\nYou entered:")
print("Position 1:", a)
print("Position 2:", b)
print("Position 3:", c)

print("\nNow let's swap them into the correct order!")

# Step 2: Swap the values
# Example swap: rotate values (c → a, a → b, b → c)
a, b, c = c, a, b

print("\nAfter swapping:")
print("Correct Position 1:", a)
print("Correct Position 2:", b)
print("Correct Position 3:", c)

print("\nGreat job! Tiya's numbers are now in the right order.")