
def merge(intervals):

    # Step 1: Sort intervals
    intervals.sort()

    # Step 2: Create empty result list
    result = []

    # Step 3: Visit every interval
    for interval in intervals:

        # If result is empty OR no overlap
        if not result or result[-1][1] < interval[0]:

            result.append(interval)

        else:
            # Merge overlapping intervals
            result[-1][1] = max(result[-1][1], interval[1])

    return result


# Main program
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

answer = merge(intervals)

print("Original intervals:", intervals)
print("Merged intervals:", answer)
