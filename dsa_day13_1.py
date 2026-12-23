
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reorderList(head):

    if head is None or head.next is None:
        return

    # Step 1: Find middle
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Step 2: Reverse second half
    second = slow.next
    slow.next = None

    prev = None

    while second:
        next_node = second.next
        second.next = prev
        prev = second
        second = next_node

    second = prev

    # Step 3: Merge two halves
    first = head

    while second:
        temp1 = first.next
        temp2 = second.next

        first.next = second
        second.next = temp1

        first = temp1
        second = temp2


def create_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def print_list(head):
    while head:
        print(head.val, end=" → ")
        head = head.next
    print("None")


# Main program
head = create_list([1, 2, 3, 4, 5])

print("Before reordering:")
print_list(head)

reorderList(head)

print("After reordering:")
print_list(head)
