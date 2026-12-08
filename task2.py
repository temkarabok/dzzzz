def count_numbers(data):  # функция подсчёта чисел
    count = 0  # счётчик
    for element in data:  # перебираем элементы
        if isinstance(element, list):  # если это список
            count = count + count_numbers(element)  # рекурсия
        elif isinstance(element, int):  # если это число
            count = count + 1  # плюс один
    return count  # возвращаем результат

print("Проверка задачи 2:")  # заголовок
print("count_numbers([2, [5, 7], [], [9, [1, 3]]]) ->", count_numbers([2, [5, 7], [], [9, [1, 3]]]))  # тест 1
print("count_numbers([]) ->", count_numbers([]))  # тест 2
print("count_numbers([[], [[]]]) ->", count_numbers([[], [[]]]))  # тест 3
print("count_numbers([1, [2, [3], 4]]) ->", count_numbers([1, [2, [3], 4]]))  # тест 4