# delete element at given index

from typing import List


def deleteAtIndex(arr: List[int], idx: int) -> List[int]:
    n = len(arr)

    # Check whether index is valid
    if idx < 0 or idx >= n:
        return arr[:]

    # Delete element at given index
    result = arr[:idx]
    result.extend(arr[idx + 1:])

    return result


# Main program
arr = list(map(int, input("Enter array elements: ").split()))

idx = int(input("Enter index to delete: "))

result = deleteAtIndex(arr, idx)

print("Original Array:", arr)
print("Array after deletion:", result)
