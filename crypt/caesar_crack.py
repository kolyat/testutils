class Caesar:
    abc_start = ord(' ')
    abc_end = ord('~')

    parts = [
        " and ", " to ", " for ", " of ", " in ", " the ", "The ", " was ",
        " can ", "ing ", "ed ", "'s ", " he ", " she ", " it ", " is ",
        " are ", ". "
    ]

    def __init__(self, text: str):
        self.abc_len = self.abc_end - self.abc_start + 1
        self.parts_len = len(self.parts)
        self.text = text

    def crypt(self, key: int) -> str:
        result = ''

        for t in self.text:
            ch_num = ord(t) - self.abc_start
            ch_num = self.abc_start + ((ch_num + key) % self.abc_len)
            result += chr(ch_num)

        return result

    def crack(self):
        key = 1
        score = 0
        result = ''

        c = 1
        while c <= self.abc_len:
            t = self.crypt(key)
            sc = sum([p in t for p in self.parts])
            if sc == self.parts_len:
                key = c
                result = t
                break
            if sc >= score:
                score = sc
                key = c
                result = t
            c += 1

        return key, result


inp = input()
julius = Caesar(inp)
_, out = julius.crack()
print(out)
