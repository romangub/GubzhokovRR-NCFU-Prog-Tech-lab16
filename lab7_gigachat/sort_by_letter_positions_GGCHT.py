from typing import List, Union

def sum_of_letter_positions(word: str) -> int:
    """
    Вычисляет сумму позиций букв в алфавите (A=1, B=2... Z=26).
    
    Параметры:
    word (str): Строка символов для вычисления суммы позиций букв.
    
    Возвращаемое значение:
    int: Сумма позиций всех букв строки.
    """
    return sum(ord(c) - ord('A') + 1 for c in word.upper() if 'A' <= c <= 'Z')

def sort_words_by_sum_of_positions(words: List[str]) -> List[str]:
    """
    Сортирует список строк по возрастанию суммы позиций букв каждой буквы слова.
    
    Параметры:
    words (List[str]): Список строк для сортировки.
    
    Возвращаемое значение:
    List[str]: Отсортированный список строк по возрастанию суммы позиций букв.
    
    Ошибки:
    TypeError: Если входной параметр не является списком строк.
    ValueError: Если элементы списка содержат символы отличные от букв латинского алфавита.
    """
    # Проверка типа входного параметра
    if not isinstance(words, list):
        raise TypeError("Входной параметр должен быть списком.")
    
    # Проверка элементов списка
    for word in words:
        if not all(c.isalpha() and c.isascii() for c in word):
            raise ValueError("Список должен содержать только строки состоящие из букв латинского алфавита.")
    
    # Основной алгоритм сортировки
    return sorted(words, key=lambda w: sum_of_letter_positions(w))

# Пример вызова функции
if __name__ == "__main__":
    try:
        input_list = ["cat", "apple", "zebra"]
        result = sort_words_by_sum_of_positions(input_list)
        print(result)
    except (TypeError, ValueError) as e:
        print(f"Ошибка: {e}")