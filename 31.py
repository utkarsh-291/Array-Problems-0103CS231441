# 31. Find Equilibrium Index: Find an index such that sum of elements on left = sum on right.

# 0103CS231441

def equilibriumIndex(arr):
    n = len(arr)

    prefixSum = []
    currSum = 0

    for x in arr:
        currSum += x
        prefixSum.append(currSum)

    postfixSum = []
    currSum = 0

    for i in range(n-1, -1, -1):
        currSum += arr[i]
        postfixSum.insert(0, currSum)

    for i in range(n):
        if prefixSum[i] == postfixSum[i]:
            return i
    return -1

print(equilibriumIndex([5, 8,2, 9, 15]))
    