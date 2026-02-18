# 13. Find Duplicates in an Array

# 0103CS231441

def findDupli(arr):
    freq = {}
    dup = []

    for el in arr:
        freq[el] = freq.get(el, 0) + 1

    for key in freq:
        if freq[key] > 1:
            dup.append(key)

    return dup

arr = [1, 2, 3, 2, 4, 3, 5]
print(findDupli(arr))