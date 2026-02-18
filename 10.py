# 10. Merge Two Sorted Arrays

# 0103CS231441

def merge(arr1, arr2):

    arr = []
    i = j = 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j] : 
            arr.append(arr1[i])
            i += 1

        else :
            arr.append(arr2[j])
            j += 1
    
    while i < len(arr1) :
        arr.append(arr1[i])
        i += 1

    while j < len(arr2) :
        arr.append(arr2[j])
        j += 1
    return arr

arr1 = [1, 4, 8]
arr2 = [3, 9, 13, 15]

print(merge(arr1, arr2))