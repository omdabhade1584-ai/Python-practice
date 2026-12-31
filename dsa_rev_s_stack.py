# Reverse a string using Stack

def reverse_string(s):
    stack = []

    # Push all characters into stack
    for char in s:
        stack.append(char)

    reversed_str = ""

    # Pop characters from stack
    while stack:
        reversed_str += stack.pop()

    return reversed_str


# Main program
s = input("Enter a string: ")

result = reverse_string(s)

print("Original String:", s)
print("Reversed String:", result)