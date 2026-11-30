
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
    print(n)
    print(n - 1)


# Recursion method 2
# Time Complexity: O(n)
# Space Complexity: O(n)

def print1ToNRecursion(n):
    if n == 0:
        return
    print1ToNRecursion(n - 1)
    print(n)    