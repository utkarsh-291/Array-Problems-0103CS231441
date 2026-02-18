# 6. Check if Array is Sorted

# 0103CS231441

def isSorted(ls):
    n = len(ls)
    for i in range(0, n-1):
        if ls[i] > ls[i+1]:
            return False
    return True

ls = [1, 2, 2, 3, 4, 5]
if isSorted(ls):
    print("Sorted!")
else:
    print("Not Sorted!")