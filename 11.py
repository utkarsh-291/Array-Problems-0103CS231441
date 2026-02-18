# 11. Remove given Element from Array

# 0103CS231441

def removeElem(arr, target) :

    res = []

    for el in arr:
        if el != target:
            res.append(el)
    return res

arr = [5, 2, 8, 1, 3, 9, 8]
target = 8
print(removeElem(arr, target))