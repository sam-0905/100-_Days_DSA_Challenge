# Brute force method

# Time Complexity: O(n)
# Space Complexity: O(1)

def printNto1(n):
    for i in range(n, 0, -1):
        print(i)


# Recursion method

# Time Complexity: O(n)
# Space Complexity: O(n) due to recursive call stack

x =10
def printNto1Rec(n):
    if (n > x): 
        n = n +1
        printNto1Rec(n)

# recursive before call 

# Time Complexity: O(n)
# Space Complexity: O(n) due to recursive call stack

def printNto1RecBefore(n):
    if (n > 0):
        print(n)
        printNto1RecBefore(n - 1)