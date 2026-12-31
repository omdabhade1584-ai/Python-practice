def binary_search(arr, target):
   
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = low + (high - low) // 2

        # Check if the target is present at mid
        if arr[mid] == target:
            return mid
        # If target is greater, ignore left half
        elif arr[mid] < target:
            low = mid + 1
        # If target is smaller, ignore right half
        else:
            high = mid - 1

    # Target was not found in the array
    return -1

numbers = [5,9,17,23,25,45,59,63,71,89]
print("Index of 59 in the array:", binary_search(numbers, 59))