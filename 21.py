# 21. Find the Kth Smallest Element

# 0103CS231441

def kthSmallest(arr, k):
    if k < 1 or k > len(arr): 
        return None
    
    arr.sort()
    return arr[k-1]


arr = [7, 10, 4, 3, 20, 15]
k = 3
print(kthSmallest(arr, k))