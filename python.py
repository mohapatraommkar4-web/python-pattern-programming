n = int(input("Enter number of rows: "))

for i in range(n):

    # P
    for j in range(n):
        if j == 0 or (i == 0 or i == n//2) and j < n-1 or (j == n-1 and i > 0 and i < n//2):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end=" ")

    # Y
    for j in range(n):
        if (i < n//2 and (j == i or j == n-1-i)) or (i >= n//2 and j == n//2):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end=" ")

    # T
    for j in range(n):
        if i == 0 or j == n//2:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end=" ")

    # H
    for j in range(n):
        if j == 0 or j == n-1 or i == n//2:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end=" ")

    # O
    for j in range(n):
        if (i == 0 or i == n-1) and j > 0 and j < n-1 or (j == 0 or j == n-1) and i > 0 and i < n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("  ", end=" ")

    # N
    for j in range(n):
        if j == 0 or j == n-1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()