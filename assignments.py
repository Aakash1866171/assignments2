n = 5  

for i in range(n):
    # Left side letters (A to n-i)
    for j in range(65, 65 + (n - i)):
        print(chr(j), end=" ")

    # Spaces in middle
    print("  " * (2 * i - 1), end="")

    # Right side letters (n-i to A)
    if i != 0:  # skip first row duplicate
        for j in range(65 + n - i - 1, 64, -1):
            print(chr(j), end=" ")

    print()
