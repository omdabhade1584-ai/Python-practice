# Longest Repeating Character Replacement
def characterReplacement(s: str, k: int) -> int:
    freq = {}
    left = 0
    max_freq = 0
    max_length = 0

    for right in range(len(s)):

        # Count current character
        freq[s[right]] = freq.get(s[right], 0) + 1

        # Update maximum frequency
        max_freq = max(max_freq, freq[s[right]])

        # Check if replacements exceed k
        while (right - left + 1) - max_freq > k:

            freq[s[left]] -= 1
            left += 1

        # Update answer
        max_length = max(max_length, right - left + 1)

    return max_length


# Main program
s = input("Enter string: ")
k = int(input("Enter k: "))

result = characterReplacement(s, k)

print("Longest repeating character substring:", result)