# Reverse a string using Array

def reverse_string(s):
    arr = []

    # Store characters in array
    for ch in s:
        arr.append(ch)

    reversed_str = ""

    # Traverse array backwards
    for i in range(len(arr) - 1, -1, -1):
        reversed_str += arr[i]

    return reversed_str


# Main program
s = input("Enter a string: ")

result = reverse_string(s)

print("Original String:", s)
print("Reversed String:", result)