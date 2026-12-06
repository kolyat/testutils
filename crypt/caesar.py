def cesar1(text: str, n: int) -> str:
    start = ord(' ')
    end = ord('~')
    out = ''

    for t in text:
        char = ord(t)
        d = n // abs(n)
        seq = [d for _ in range(abs(n))]
        for i in seq:
            char += i
            if char < start:
                char = end
            if char > end:
                char = start
        out += chr(char)

    return out


def cesar2(text: str, key: int) -> str:
    abc_start = ord(' ')
    abc_len = 95  # up to ord('~')
    result = ''

    for ch in text:
        # Вычисляем позицию буквы в алфавите
        ch_num = ord(ch) - abc_start
        # Вычисляем новую позицию с учетом сдвига
        ch_num = abc_start + ((ch_num + key) % abc_len)
        result += chr(ch_num)

    return result


out = cesar2('This is a Secret Message', 12)
print(out)
