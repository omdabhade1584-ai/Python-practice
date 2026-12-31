# Duplicate Zeros

from typing import List


def duplicateZeros(arr: List[int]) -> List[int]:
    n = len(arr)

    if n == 0:
        return arr

    # Count zeros that can be duplicated
    zeros_to_duplicate = 0
    last_idx = n - 1
    i = 0

    while i <= last_idx - zeros_to_duplicate:
        if arr[i] == 0:

            # Handle zero at the last boundary
            if i == last_idx - zeros_to_duplicate:
                arr[last_idx] = 0
                last_idx -= 1
                break

            zeros_to_duplicate += 1

        i += 1

    # Duplicate zeros from right to left
    write_idx = last_idx - zeros_to_duplicate

    for read_idx in range(write_idx, -1, -1):

        if arr[read_idx] == 0:
            arr[read_idx + zeros_to_duplicate] = 0
            zeros_to_duplicate -= 1
            arr[read_idx + zeros_to_duplicate] = 0

        else:
            arr[read_idx + zeros_to_duplicate] = arr[read_idx]

    return arr


# Main program
arr = list(map(int, input("Enter array elements: ").split()))

result = duplicateZeros(arr)

print("Array after duplicating zeros:", result)
