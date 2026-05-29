from typing import List, Optional

CONST_GLOBAL_VALUE = 100  # Константа вместо глобальной переменной


def add_numbers(x: int, y: int) -> int:
    """
    Суммирует два числа x и y.
    :param x: Первое число
    :param y: Второе число
    :return: Сумма двух чисел
    """
    return x + y


def complex_calculation(a: float, b: float, c: float) -> float:
    """
    Выполняет сложную арифметическую операцию a * b + c, делит результат пополам.
    :param a: Первый множитель
    :param b: Второй множитель
    :param c: Число, добавляемое после умножения
    :return: Результат вычислений
    """
    try:
        result = ((a * b) + c) / 2
        return result
    except ZeroDivisionError:
        raise ValueError("Ошибка деления на ноль")


def even_odd_processing(numbers: List[int]) -> List[int]:
    """
    Для каждого элемента списка применяет удвоение четных чисел и утроение нечетных.
    :param numbers: Входной список целых чисел
    :return: Список обработанных значений
    """
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num * 2)
        else:
            result.append(num * 3)
    return result


def fetch_user(user_id: int) -> Optional[str]:
    """
    Возвращает имя пользователя по идентификатору.
    Если пользователь не найден — возвращает None.
    :param user_id: Идентификатор пользователя
    :return: Имя пользователя или None
    """
    if user_id == 1:
        return "Alice"
    elif user_id == 2:
        return "Bob"
    else:
        return None
    # Дополнительно можно добавить обработку исключений
    try:
        if not isinstance(user_id, int):
            raise TypeError(f"Пользовательский ID должен быть целым числом, получено {type(user_id)}")
    except Exception as e:
        print(f"Ошибка получения пользователя: {e}")
        return None