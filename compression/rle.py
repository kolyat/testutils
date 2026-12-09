def rle_compress(text: str) -> str:
    result = []
    max_len = 9

    p = 0
    while p < len(text):
        buf = text[p]
        c = 1
        while c < max_len:
            try:
                if text[p+c] == buf:
                    c += 1
                else:
                    break
            except IndexError:
                break
        result.append(buf)
        result.append(str(c))
        p += c
    return ''.join(result)

    result = ''
    max_len = 9
    # Текущий символ
    c = text[0]
    # Длина текущей последовательности
    n = 1

    for l in text[1:]:
        if c != l or (c == l and n == max_len):
            # Формируем результат
            result += f'{c}{n}'
            # Сбрасываем значения
            c, n = l, 1
        else:
            n += 1

    # Добавляем последнюю серию
    if n > 0:
        result += f'{c}{n}'


def rle_decompress(text: str) -> str:
    result = []

    for i in range(0, len(text), 2):
        result.append(text[i] * int(text[i+1]))

    return ''.join(result)
