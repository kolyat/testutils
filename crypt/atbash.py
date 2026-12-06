def atbash(text: str) -> str:
    abc_start = ord(' ')
    abc_end = ord('~')
    result = ''

    for char in text:
        ch_num = ord(char) - abc_start
        result += chr(abc_end - ch_num)

    return result


out = atbash('This is a Secret Message')
print(out)
