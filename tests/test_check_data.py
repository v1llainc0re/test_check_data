import pytest
from app.utils.check_data import check_total_cost

# Пограничные
def test_total_cost_1():
    """
    Проверка правильности вычисления стоимости. Диапазон от 0 до 100. Пограничное значение 1 = 10р
    :return:
    """
    input_data = 1
    expected_result = 10
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_100():
    """
    Проверка правильности вычисления стоимости. Диапазон от 0 до 100. Пограничное значение 100 = 10р
    :return:
    """
    input_data = 100
    expected_result = 1000
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_101():
    """
    Проверка правильности вычисления стоимости. Диапазон от 101 до 200. Пограничное значение 101 = 9р
    :return:
    """
    input_data = 101
    expected_result = 909
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_200():
    """
    Проверка правильности вычисления стоимости. Диапазон от 101 до 200. Пограничное значение 200 = 9р
    :return:
    """
    input_data = 200
    expected_result = 1800
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_201():
    """
    Проверка правильности вычисления стоимости. Диапазон от 201 до 300. Пограничное значение 201 = 8р
    :return:
    """
    input_data = 201
    expected_result = 1608
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_300():
    """
    Проверка правильности вычисления стоимости. Диапазон от 201 до 300. Пограничное значение 300 = 8р
    :return:
    """
    input_data = 300
    expected_result = 2400
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_301():
    """
    Проверка правильности вычисления стоимости. Диапазон свыше 300. Пограничное значение 301 = 7р
    :return:
    """
    input_data = 301
    expected_result = 2107
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

# Средние в диапазоне
def test_total_cost_1_100():
    """
    Проверка правильности вычисления стоимости. Диапазон от 0 до 100. Непограничное значение = 10р
    :return:
    """
    input_data = 50
    expected_result = 500
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_101_200():
    """
    Проверка правильности вычисления стоимости. Диапазон от 101 до 200. Непограничное значение = 9р
    :return:
    """
    input_data = 150
    expected_result = 1350
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_201_300():
    """
    Проверка правильности вычисления стоимости. Диапазон от 201 до 300. Непограничное значение = 8р
    :return:
    """
    input_data = 250
    expected_result = 2000
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

def test_total_cost_more_300():
    """
    Проверка правильности вычисления стоимости. Диапазон свыше 300. Непограничное значение = 7р
    :return:
    """
    input_data = 350
    expected_result = 2450
    actual_result = check_total_cost(input_data)
    assert actual_result == expected_result

# Неверные
def test_total_cost_null():
    """
    Проверка правильности вычисления стоимости. Ошибка: пустое поле
    :return:
    """
    input_data = ""
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Заполните текстовое поле"

def test_total_cost_symbols():
    """
    Проверка правильности вычисления стоимости. Ошибка: символы
    :return:
    """
    input_data = "!dsf@&fd"
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Некорректное значение"

def test_total_cost_space():
    """
    Проверка правильности вычисления стоимости. Ошибка: пробел
    :return:
    """
    input_data = " "
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Некорректное значение"

def test_total_cost_minus():
    """
    Проверка правильности вычисления стоимости. Ошибка: отрицательное число
    :return:
    """
    input_data = -21
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Некорректное значение"

def test_total_cost_zero():
    """
    Проверка правильности вычисления стоимости. Ошибка: ноль
    :return:
    """
    input_data = 0
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Некорректное значение"

def test_total_cost_float():
    """
    Проверка правильности вычисления стоимости. Ошибка: дробное число
    :return:
    """
    input_data = 301.99
    
    with pytest.raises(ValueError) as exc_info:
        check_total_cost(input_data)
    
    assert str(exc_info.value) == "Некорректное значение"

#параметризация

test_cases = [
(1, 10), # минимальное количество в первом диапазоне (1–100), 1*10=10
(50, 500), # среднее значение в первом диапазоне, 50*10=500
(100, 1000), # максимальное количество первого диапазона, 100*10=1000
(101, 909), # минимальное значение второго диапазона (101–200), 101*9=909
(150, 1350), # среднее значение второго диапазона, 150*9=1350
(200, 1800), # максимальное количество второго диапазона, 200*9=1800
(201, 1608), # минимальное значение третьего диапазона (201–300), 201*8=1608
(250, 2000), # среднее значение третьего диапазона, 250*8=2000
(300, 2400), # максимальное количество третьего диапазона, 300*8=2400
(350, 2450) # среднее значение четвертого диапазона (300+), 350*7=2450
]

@pytest.mark.parametrize("input_data, expected_result", test_cases)
def test_total_cost_testcases(input_data, expected_result):

    # Act
    actual_result = check_total_cost(input_data)

    # Assert
    assert actual_result == expected_result


expected_message= [
    (0, "Некорректное значение"),
    (-5, "Некорректное значение"),
    ("ghg", "Некорректное значение"),
    ("!dsf@&fd", "Некорректное значение"),
    ("", "Заполните текстовое поле"),
    (" ", "Некорректное значение"),
    (301.99, "Некорректное значение")
]

@pytest.mark.parametrize("input_data, expected_message", expected_message)
def test_total_cost_exp_message(input_data, expected_message):

    # Act
    with pytest.raises(ValueError) as excinfo:
        check_total_cost(input_data)

    # Assert
    # Проверяем, что текст ошибки совпадает с ожидаемым полностью
    assert str(excinfo.value) == expected_message