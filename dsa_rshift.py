
# right shift of an array by K positions

from typing import List


def rightShift(arr: List[int], K: int) -> List[int]:
    n = len(arr)

    # Check if shifting is required
    if n == 0 or K <= 0:
        return arr[:]

    # If K is greater than or equal to array length
    if K >= n:
        return [0] * n

    # Perform right shift
    shifted = [0] * K
    shifted.extend(arr[:n-K])

    return shifted


# Main program
arr = list(map(int, input("Enter array elements: ").split()))

K = int(input("Enter number of positions to shift: "))

result = rightShift(arr, K)

print("Original Array:", arr)
print("Array after right shift:", result)
