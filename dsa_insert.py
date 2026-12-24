# Insert Element at a Given Position:
from typing import List

def insertAtPosition(arr: List[int], X: int, P: int) -> List[int]:
    n = len(arr)

    # Check valid position
    if n == 0 or P < 0 or P >= n:
        return arr[:]

    # Insert element at position P
    result = arr[:P]
    result.append(X)
    result.extend(arr[P:n-1])

    return result


# Main program
arr = list(map(int, input("Enter array elements: ").split()))

X = int(input("Enter element to insert: "))
P = int(input("Enter position: "))

result = insertAtPosition(arr, X, P)

print("Original Array:", arr)
print("Array after insertion:", result)
