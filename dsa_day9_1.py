
def eraseOverlapIntervals(intervals):

    # Step 1: Sort intervals by ending value
    intervals.sort(key=lambda x: x[1])

    # Step 2: Keep track of ending value
    end = intervals[0][1]

    # Step 3: Count removed intervals
    count = 0

    # Step 4: Check remaining intervals
    for i in range(1, len(intervals)):

        # If overlapping
        if intervals[i][0] < end:

            # Remove current interval
            count += 1

        else:
            # Keep current interval
            end = intervals[i][1]

    return count


# Main program
intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]

answer = eraseOverlapIntervals(intervals)

print("Original intervals:", intervals)
print("Minimum intervals to remove:", answer)

