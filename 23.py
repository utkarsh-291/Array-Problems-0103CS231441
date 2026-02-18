# 23. Maximum Sum Subarray (Kadane's Algorithm)

# 0103CS231441

def kadane(arr):
    n = len(arr)
    maxSum = 0
    currSum = 0

    for i in range(1, n):
        currSum = max(arr[i], currSum + arr[i])
        maxSum = max(maxSum, currSum)

    return maxSum

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(kadane(arr))