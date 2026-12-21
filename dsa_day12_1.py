
# Create Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Merge two sorted linked lists
def mergeTwoLists(list1, list2):

    dummy = ListNode()
    current = dummy

    while list1 and list2:

        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next

        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    # Attach remaining nodes
    if list1:
        current.next = list1

    if list2:
        current.next = list2

    return dummy.next

# Merge K sorted linked lists
def mergeKLists(lists):

    if not lists:
        return None

    # Start by merging lists in pairs
    interval = 1
    k = len(lists)

    while interval < k:

        for i in range(0, k - interval, interval * 2):

            lists[i] = mergeTwoLists(
                lists[i],
                lists[i + interval]
            )

        interval *= 2

    return lists[0]

# Function to create a linked list
def createList(arr):

    dummy = ListNode()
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
lists = [
    [1, 4, 5],
    [1, 3, 4],
    [2, 6]
]

# Convert arrays into linked lists
linked_lists = [createList(arr) for arr in lists]

# Merge all linked lists
answer = mergeKLists(linked_lists)

print("Merged Linked List:")
printList(answer)