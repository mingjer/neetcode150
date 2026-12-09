# 271. Encode and Decode Strings

strs = ["Hello","World"]
strs = ["lint", "co#de", "love"]

def encode(inputArr):
    res = ''
    for c in inputArr:
        res += str(len(c)) + '#' + c

    return res

def decode(inputString):
    res = []

    l, r = 0, 0

    while r < len(inputString):
        if inputString[r] == '#':
            length = int(inputString[l: r])
            res.append(inputString[r + 1: r + length + 1])
            r = r + length + 1
            l = r
        r += 1
    return res

print(decode(encode(strs)))