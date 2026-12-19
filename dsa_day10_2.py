
# Create a Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Reverse Linked List
def reverseList(head):

    prev = None
    current = head

    while current is not None:

        # Step 1: Save next node
        next_node = current.next

        # Step 2: Reverse the link
        current.next = prev

        # Step 3: Move prev forward
        prev = current

        # Step 4: Move current forward
        current = next_node

    return prev


# Create Linked List
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)


# Print original Linked List
print("Original Linked List:")

temp = head
while temp:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")


# Reverse Linked List
head = reverseList(head)


# Print reversed Linked List
print("Reversed Linked List:")

temp = head
while temp:
    print(temp.val, end=" -> ")
    temp = temp.next

print("None")
