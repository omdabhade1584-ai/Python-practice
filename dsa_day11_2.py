
# Create Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):

    # Step 1: Create dummy node
    dummy = ListNode()
    current = dummy

    # Step 2: Compare both lists
    while list1 and list2:

        if list1.val <= list2.val:

            current.next = list1
            list1 = list1.next

        else:

            current.next = list2
            list2 = list2.next

        # Move current forward
        current = current.next

    # Step 3: Attach remaining nodes
    if list1:
        current.next = list1

    if list2:
        current.next = list2

    # Step 4: Return merged list
    return dummy.next

# Function to print linked list
def printList(head):

    while head:
        print(head.val, end=" -> ")
        head = head.next

    print("None")

# Main program

# First linked list: 1 -> 2 -> 4
list1 = ListNode(1)
list1.next = ListNode(2)
list1.next.next = ListNode(4)

# Second linked list: 1 -> 3 -> 4
list2 = ListNode(1)
list2.next = ListNode(3)
list2.next.next = ListNode(4)

print("List 1:")
printList(list1)

print("List 2:")
printList(list2)

# Merge both lists
merged = mergeTwoLists(list1, list2)

print("Merged List:")
printList(merged)

