# 26. Find Peak Element: A peak element is greater than its neighbors. Find one such element.

# 0103CS231441

def peak(arr):
    n = len(arr)

    if n == 0:
        return None
    if n == 1:
        return arr[0]
    
    if arr[0] > arr[1] : 
        return arr[0]
    if arr[n-1] > arr[n-2] : 
        return arr[n-1]

    for i in range(1, n-1):
        if arr[i] > arr[i-1] and arr[i] > arr[i+1]:
            return arr[i]
        
    return None

print(peak([5, 2, 3, 9, 4]))