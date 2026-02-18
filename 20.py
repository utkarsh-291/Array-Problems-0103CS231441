# 20. Rotate Array to the Left by k Positions

# 0103CS231441

def rotateLeft(ls, k):
    n = len(ls)
    if n == 0:
        return ls
    k = k % n

    def reverse(l, r):
        while l < r:
            ls[l], ls[r] = ls[r], ls[l]
            l += 1
            r -= 1

    reverse(0, k-1)
    reverse(k, n-1)
    reverse(0, n-1)

    return ls

ls = [2, 3, 1, 4, 8]
print(rotateLeft(ls, 6))