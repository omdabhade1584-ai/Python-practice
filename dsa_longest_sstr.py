# Longest Substring Without Repeating Characters


def lengthOfLongestSubstring(s: str) -> int:

    seen = set()
    left = 0
    max_length = 0

    for right in range(len(s)):

        # Remove repeated characters
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        # Add current character
        seen.add(s[right])

        # Calculate window length
        current_length = right - left + 1

        max_length = max(max_length, current_length)

    return max_length


# Main program
s = input("Enter a string: ")

result = lengthOfLongestSubstring(s)

print("Length of longest substring:", result)
