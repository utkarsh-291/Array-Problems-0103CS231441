# 16. Check if Two Arrays Are Equal: if two arrays contain the same elements

# 0103CS231441

def areEqual(arr1, arr2):
    m = len(arr1)
    n = len(arr2)

    if m != n:
        return False

    freq = {}

    for x in arr1:
        freq[x] = freq.get(x, 0) + 1

    for x in arr2:
        if x not in freq or freq[x] == 0:
            return False
        freq[x] -= 1
    
    return True

print(areEqual([1,5, 2], [5, 2, 1]))
print(areEqual([4, 2, 1], [4, 4, 2]))

