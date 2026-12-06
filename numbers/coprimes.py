def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


a = int(input())
b = int(input())
print(1 if gcd(a, b) == 1 else 0)
