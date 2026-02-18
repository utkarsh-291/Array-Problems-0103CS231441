#  1. Reverse an Array

#  0103CS231441

def rev(ls):
    n = len(ls)
    left = 0
    right = n-1

    while(left < right):
        ls[left], ls[right] = ls[right], ls[left]
        left += 1
        right -= 1
    
    for el in ls:
        print(el, end=" ")

ls = [3, 5, 1, 9, 7, 0]

rev(ls)