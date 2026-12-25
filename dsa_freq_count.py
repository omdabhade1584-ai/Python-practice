# count the frequency of every digit (0–9) in a given number.

def countFreq(n: int) -> list[int]:

    # Create frequency array for digits 0 to 9
    digit_counts = [0] * 10

    # Handle zero separately
    if n == 0:
        digit_counts[0] = 1
        return digit_counts

    # Count frequency of each digit
    while n > 0:
        current_digit = n % 10
        digit_counts[current_digit] += 1
        n //= 10

    return digit_counts


# Main program
n = int(input("Enter a number: "))

result = countFreq(n)

print("Digit Frequencies:")

for digit in range(10):
    print(digit, ":", result[digit])
