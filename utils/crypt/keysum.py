def keysum(text: str, key: str) -> str:
    abc = ' abcdefghijklmnopqrstuvwxyz'
    abc_len = len(abc)
    abc_nums = range(1, abc_len+1)
    abc_num = dict(zip(abc, abc_nums))
    num_abc = dict(zip(abc_nums, abc))

    # k = ''
    # while len(k) < len(text):
    #     k += key

    result = ''
    for i, t in enumerate(text, 0):
        # n = abc_num[t] + abc_num[k[i]]
        # if n > abc_len:
        #     n -= abc_len
        # result += num_abc[n]

        t_ch_code = abc_num[t] - 1
        # Циклично получаем значение ключа
        k_ch = key[i % len(key)]
        k_ch_code = abc_num[k_ch]
        # Шифруем
        result += num_abc[(t_ch_code + k_ch_code) % abc_len + 1]

    return result


inp = input()
key = input()
print(keysum(inp, key))
