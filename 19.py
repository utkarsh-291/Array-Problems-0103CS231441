# 19. Find Subarray with Given Sum.

# 0103CS231441

def solve(arr, sum) :
    n = len(arr)
    l = 0
    currSum = 0

    for r in range(n):
        currSum += arr[r]

        while currSum > sum and l <= r:
            currSum -= arr[l]
            l += 1

        if currSum == sum :
            return l, r
    return None

arr = [4, 5, 22, 2, 10]
target = 34

print(solve(arr, target))