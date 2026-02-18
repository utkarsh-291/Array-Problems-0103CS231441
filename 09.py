# 9. Remove Duplicates from Array: Remove duplicates from the array while maintaining order.

# 0103CS231441

def removeDupli(ls):
    seen = set()

    res = []

    for el in ls:
        if el not in seen:
            seen.add(el)
            res.append(el)

    for el in res:
        print(el, end=" ")

ls = [2, 4, 3, 2, 5, 3]
removeDupli(ls)

