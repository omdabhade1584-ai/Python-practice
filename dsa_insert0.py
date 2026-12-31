# Insert Zero After Every Element:

from typing import List

def insertZeroAfterEveryElement(arr: List[int]) -> List[int]:
    n = len(arr)
    result = []

    for value in arr:
        result.append(value)

        if len(result) == n:
            break

        result.append(0)

        if len(result) == n:
            break

    return result

# Main program
arr = list(map(int, input("Enter array elements: ").split()))

result = insertZeroAfterEveryElement(arr)

print("Original Array:", arr)
print("Array after inserting zeros:", result)