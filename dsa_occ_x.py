# delete all occurrences of a given element X

from typing import List


def deleteAllOccurrences(arr: List[int], X: int) -> List[int]:

    # Keep elements that are not equal to X
    filtered = [value for value in arr if value != X]

    # Fill remaining positions with zeros
    zeros_needed = len(arr) - len(filtered)
    filtered.extend([0] * zeros_needed)

    return filtered


# Main program
arr = list(map(int, input("Enter array elements: ").split()))

X = int(input("Enter element to delete: "))

result = deleteAllOccurrences(arr, X)

print("Original Array:", arr)
print("Array after deletion:", result)
