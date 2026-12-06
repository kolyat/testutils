import math


def count_ones(d: int) -> int:
    if d == 0:
        return 0
    return d % 2 + count_ones(d // 2)


def public_exponent(phi_n: int) -> int:
    def sum_ones(a: int) -> int:
        return sum(list(map(int, list(format(a, 'b')))))

    exps = [i for i in range(1, phi_n) if math.gcd(phi_n, i) == 1]
    exps = sorted(exps)[len(exps)//2:]

    result = exps[-1]
    score = sum_ones(result)
    for e in exps[::-1]:
        s = sum_ones(e)
        if s < score:
            score = s
            result = e

    return result


_phi_n = int(input())
print(public_exponent(_phi_n))
