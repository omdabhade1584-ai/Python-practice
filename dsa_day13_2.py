
def longest_substring(s):

    seen = set()

    left = 0
    max_length = 0

    for right in range(len(s)):

        # Remove duplicate characters
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        # Add current character
        seen.add(s[right])

        # Calculate substring length
        length = right - left + 1

        max_length = max(max_length, length)

    return max_length


# Main program
s = "abcabcbb"

result = longest_substring(s)

print("Longest substring length:", result)
