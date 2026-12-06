def is_prime(number: int) -> int:
    # divs = [i for i in range(2, int(pow(number, 1/2)) + 1)
    #         if i % 2 != 0 or i == 2]
    # for d in divs:
    #     if number % d == 0:
    #         return 0
    # return 1

    # Все числа от 1 до 3-х простые
    if 1 <= number <= 3:
        return 1

    # Проверяем на четность
    if number % 2 == 0:
        return 0

    # Основная проверка с шагом 2 начиная с 3
    for i in range(3, int(pow(number, 1/2)) + 1, 2):
        if number % i == 0:
            return 0

    return 1


num = int(input())
print(is_prime(num))
