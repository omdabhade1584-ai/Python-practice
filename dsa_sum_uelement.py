# find the sum of all unique elements in an array

from collections import Counter
from typing import List


def sumOfUnique(nums: List[int]) -> int:

    # Count frequency of each element
    freq = Counter(nums)

    total = 0

    # Add elements that appear exactly once
    for value, count in freq.items():
        if count == 1:
            total += value

    return total


# Main program
nums = list(map(int, input("Enter array elements: ").split()))

result = sumOfUnique(nums)

print("Sum of unique elements:", result)
