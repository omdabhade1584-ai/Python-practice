# Inter-Value Shuffle


from typing import List


def shuffleInterleaved(nums: List[int], n: int) -> List[int]:

    result = []

    # Interleave elements from both halves
    for i in range(n):
        result.append(nums[i])
        result.append(nums[n + i])

    return result


# Main program
nums = list(map(int, input("Enter array elements: ").split()))

n = int(input("Enter the size of each half: "))

result = shuffleInterleaved(nums, n)

print("Original Array:", nums)
print("Shuffled Array:", result)
