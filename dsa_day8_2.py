
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort()

        result = []

        for interval in intervals:

            # If result is empty OR no overlap
            if not result or result[-1][1] < interval[0]:
                result.append(interval)

            else:
                # Merge overlapping intervals
                result[-1][1] = max(result[-1][1], interval[1])

        return result


intervals = [[1,4],[0,2],[3,5],[7,9],[8,10]]

obj = Solution()
print(obj.merge(intervals))