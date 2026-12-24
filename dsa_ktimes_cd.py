# Count Digits Appearing at Least K Times


def countFreq(n: int, k: int) -> list[int]:

    if k <= 0:
        return []

    # Create frequency array for digits 0 to 9
    freq = [0] * 10

    # Handle zero separately
    if n == 0:
        freq[0] = 1
    else:
        while n > 0:
            digit = n % 10
            freq[digit] += 1
            n //= 10

    # Return digits occurring at least K times
    return [digit for digit in range(10) if freq[digit] >= k]


# Main program
n = int(input("Enter a number: "))
k = int(input("Enter frequency K: "))

result = countFreq(n, k)

print("Digits occurring at least", k, "times:", result)
