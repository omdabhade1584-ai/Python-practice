
# Create Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def hasCycle(head):

    # Step 1: Initialize two pointers
    slow = head
    fast = head

    # Step 2: Move until fast reaches the end
    while fast and fast.next:

        # Slow moves one step
        slow = slow.next

        # Fast moves two steps
        fast = fast.next.next

        # Step 3: Check whether they meet
        if slow == fast:
            return True

    # No cycle found
    return False

# Main program: Create linked list
head = ListNode(3)
node2 = ListNode(2)
node3 = ListNode(0)
node4 = ListNode(-4)

head.next = node2
node2.next = node3
node3.next = node4

# Create cycle: Last node points to node2
node4.next = node2

# Check cycle
answer = hasCycle(head)

print("Cycle exists:", answer)