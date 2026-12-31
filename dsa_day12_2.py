
# Create Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def removeNthFromEnd(head, n):

    # Step 1: Create dummy node
    dummy = ListNode(0)
    dummy.next = head

    # Step 2: Initialize two pointers
    slow = dummy
    fast = dummy

    # Step 3: Move fast ahead by n + 1 steps
    for i in range(n + 1):
        fast = fast.next

    # Step 4: Move both pointers
    while fast:
        slow = slow.next
        fast = fast.next

    # Step 5: Remove the nth node
    slow.next = slow.next.next

    # Step 6: Return updated head
    return dummy.next


# Function to create linked list
def createList(arr):

    dummy = ListNode(0)
    current = dummy

    for value in arr:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Function to print linked list
def printList(head):

    while head:
        print(head.val, end=" -> ")
        head = head.next

    print("None")


# Main program
head = createList([1, 2, 3, 4, 5])
n = 2

print("Original List:")
printList(head)

head = removeNthFromEnd(head, n)

print("After Removing Node:")
printList(head)
