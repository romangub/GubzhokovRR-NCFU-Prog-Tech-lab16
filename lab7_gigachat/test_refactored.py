import pytest
from typing import List, Optional

# Импортируем модули функций
from your_module_name import (
    add_numbers,
    complex_calculation,
    even_odd_processing,
    fetch_user
)

CONST_GLOBAL_VALUE = 100  # Сохраняем глобальную константу для тестов

# Тесты для функции add_numbers
def test_add_numbers():
    assert add_numbers(5, 7) == 12
    assert add_numbers(-4, 9) == 5
    with pytest.raises(TypeError):
        add_numbers('x', 8)

# Тесты для функции complex_calculation
def test_complex_calculation():
    assert complex_calculation(2, 3, 4) == 5.0
    with pytest.raises(ValueError):
        complex_calculation(2, 0, 4)

# Тесты для даже-нечетной обработки чисел
def test_even_odd_processing():
    assert even_odd_processing([2, 3, 4]) == [4, 9, 8]
    assert even_odd_processing([-6, 7, 8]) == [-12, 21, 16]
    with pytest.raises(TypeError):
        even_odd_processing(['a', 'b'])

# Тесты для получения имени пользователя
def test_fetch_user():
    assert fetch_user(1) == "Alice"
    assert fetch_user(2) == "Bob"
    assert fetch_user(3) is None
    with pytest.raises(TypeError):
        fetch_user("string")
    with pytest.warns(UserWarning):
        fetch_user(None)