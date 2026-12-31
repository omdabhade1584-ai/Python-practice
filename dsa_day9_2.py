
def setZeroes(matrix):

    rows = len(matrix)
    cols = len(matrix[0])

    # Step 1: Store rows and columns containing zero
    zero_rows = set()
    zero_cols = set()

    for i in range(rows):
        for j in range(cols):

            if matrix[i][j] == 0:
                zero_rows.add(i)
                zero_cols.add(j)

    # Step 2: Make required rows and columns zero
    for i in range(rows):
        for j in range(cols):

            if i in zero_rows or j in zero_cols:
                matrix[i][j] = 0

    return matrix


# Main program
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

print("Original Matrix:")
for row in matrix:
    print(row)

setZeroes(matrix)

print("\nMatrix after setting zeroes:")
for row in matrix:
    print(row)
