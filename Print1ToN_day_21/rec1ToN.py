
# Brute force method

# Time Complexity: O(n)
# Space Complexity: O(1)


def print1ToN(n):
    for i in range(1, n + 1):
        print(i)




# recursion  method

# Time Complexity: O(n)
# Space Complexity: O(n)

def print(n):
    if n == 0:
        return
    print(n - 1)
    print(n)

    