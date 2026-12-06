def primes(n: int) -> list:
    # Создаем булев список длиной n
    # True - число простое, False - составное
    l = [True] * (n // 2 + 1)
    # Результирующий список простых чисел.
    result = [2]

    # Начальное значение
    p = 3
    # Начинаем перебирать все числа
    while p <= n:
        # Вычисляем реальный индекс
        i = p // 2

        if l[i]:
            # Добавляеем очередное простое число
            result.append(p)
            # Проход вперед для отметки чисел кратных p
            factor = 2  # Множитель
            p_mult = p * factor  # Число кратное p

            # Проходим по всем кратным числам и отмечаем их как False
            while p_mult <= n:
                # Обработка только нечетных чисел.
                if p_mult % 2 == 1:
                    l[p_mult // 2] = False
                factor += 1
                p_mult = p * factor

        p += 2

    return result


num = int(input())
print(*primes(num))
