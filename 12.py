# 12. Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n.

# 0103CS231441

def missing(arr) :
    n = max(arr)
    counting = []

    for i in range(0, n+1):
        counting.append(-1)

    for el in arr:
        if el <= n:
            counting[el] = 1
    
    for i in range(1, n+1):
        if counting[i] == -1:
            return i

    return -1

def optimized(arr):
    n = max(arr)

    expected = n * (n+1) // 2
    actual = sum(arr)
    return expected - actual

arr = [4, 2, 5, 1, 0]
print(missing(arr))
print(optimized(arr))
