def linear_search(arr, target):
    
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1
arr=[5,9,17,23,25,45,59,63,71,89]
print("Index of 25 in the array:", linear_search(arr, 25))