def count_digit(number, digit):  #функция подсчёта цифры
    if number < 10:  #базовый случай
        if number == digit:  #цифра совпала
            return 1  #возвращаем 1
        else:  #цифра не совпала
            return 0  #возвращаем 0
    
    if number % 10 == digit:  #проверяем последнюю цифру
        return 1 + count_digit(number // 10, digit)  #совпала, прибавляем 1
    else:  # не совпала
        return count_digit(number // 10, digit)  #просто рекурсия

print("Проверка задачи 1:")  #заголовок
print("count_digit(707170, 7) ->", count_digit(707170, 7))  #тест 1
print("count_digit(12121, 1) ->", count_digit(12121, 1))  #тест 2
print("count_digit(0, 0) ->", count_digit(0, 0))  #тест 3
print("count_digit(1234, 9) ->", count_digit(1234, 9))  #тест 4