def pairs(text: str, key: str) -> str:
    s = key + key.upper() + key[::-1] + key.upper()[::-1]
    l = len(s)
    c = 0
    m = {}
    while c < l:
        m.update({s[c]: s[c+1]})
        c += 2

    result = ''.join([m.get(t, t) for t in text])
    return result


inp = input()
key = input()
print(pairs(inp, key))
