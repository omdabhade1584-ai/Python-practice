# Reverse a string using linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse_string(s):
    head = None

    # Insert each character at the beginning
    for ch in s:
        new_node = Node(ch)
        new_node.next = head
        head = new_node

    # Traverse linked list
    reversed_str = ""
    current = head

    while current is not None:
        reversed_str += current.data
        current = current.next

    return reversed_str


# Main program
s = input("Enter a string: ")

result = reverse_string(s)

print("Original String:", s)
print("Reversed String:", result)