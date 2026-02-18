# 32. Find Maximum Product Pair: Find two elements whose product is maximum.

# 0103CS231441

def maximumProductPair(arr):
    n = len(arr)
    res = [arr[0], arr[1]]

    mxProduct = arr[0] * arr[1]

    for i in range(n):
        for j in range(i+1, n):
            if arr[i] * arr[j] > mxProduct:
                mxProduct = arr[i] * arr[j]
                res = [arr[i], arr[j]]

    return res

arr = [5, 2, 6, 1, 8]
print(maximumProductPair(arr))

    