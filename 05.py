# 5. Count Frequency of Elements

# 0103CS231441

def countFreq(ls):
    n = len(ls)

    freq = {}
    for el in ls:
        freq[el] = freq.get(el, 0) + 1

    print("element frequencies")
    for key, value in freq.items():
        print(key, end=" - ")
        print(value)

ls = [1, 2, 2, 3, 1, 4, 2, 1, 4, 5]
countFreq(ls)