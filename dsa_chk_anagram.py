# Check if Two Numbers Are Anagrams

def anagram(n1: int, n2: int) -> bool:

    # Create frequency balance array
    digit_balance = [0] * 10

    # Function to count digit frequencies
    def record_digits(num: int, delta: int) -> None:

        if num == 0:
            digit_balance[0] += delta
            return

        while num > 0:
            digit = num % 10
            digit_balance[digit] += delta
            num //= 10

    # Add frequencies of first number
    record_digits(n1, 1)

    # Subtract frequencies of second number
    record_digits(n2, -1)

    # Check whether all digit frequencies are equal
    return all(count == 0 for count in digit_balance)


# Main program
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

if anagram(n1, n2):
    print("The numbers are Anagrams")
else:
    print("The numbers are Not Anagrams")
