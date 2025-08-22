from collections import defaultdict

def isUnique(sent):
    arr = str(sent)
    freq = defaultdict(int)

    for ch in arr:
        freq[ch] += 1

    return all(val == 1 for val in freq.values())

print(isUnique("hello"))   # False
print(isUnique("123"))   # True
print(isUnique(117))  #False
