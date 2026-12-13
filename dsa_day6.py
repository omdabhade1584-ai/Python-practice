def trailingZeroes(n: int) -> int:
 
    count = 0
    
    # Keep dividing n by 5, adding each quotient to the count
    while n >= 5:
        n //= 5
        count += n
    
    return count


if __name__ == "__main__":
    test_cases = [3, 5, 10, 25, 100, 0]
    for n in test_cases:
        print(f"n = {n:>3}  ->  trailing zeroes = {trailingZeroes(n)}")