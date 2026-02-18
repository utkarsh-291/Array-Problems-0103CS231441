# 33. Find Maximum Difference (j > i)

# 0103CS231441

def maximumDifference(arr) :
    n = len(arr)
    mxDiff = arr[1] - arr[0]

    for i in range(n-1):
        for j in range(i+1, n):
            currDiff = arr[j] - arr[i]
            if currDiff > mxDiff : 
                mxDiff = currDiff

    return mxDiff

print(maximumDifference([2,3,10, 6, 4, 8, 1]))