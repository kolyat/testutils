def rot13(text: str) -> str:
    abc = 'NOPQRSTUVWXYZABCDEFGHIJKLM[\]^_`nopqrstuvwxyzabcdefghijklm'
    result = ''

    for t in text:
        if t.isalpha():
            result += abc[ord(t)-65]
        else:
            result += t

    return result


inp = input()
print(rot13(inp))
