def reverse(text: str, block_len: int) -> str:
    c = 0
    l = len(text)
    result = ''

    while c < l:
        result += text[c:c+block_len][::-1]
        c += block_len

    return result


n = int(input())
inp = input()

print(reverse(inp, n))
