def  check_total_cost(input_data:int)->float:
    """
    Проверка правильности вычисления стоимости
    :param input_data: пользовательский ввод строки
    :raises ValueError: если строка пуста, содержит отрицательное или дробное число, пробелы и другие символы
    """
    if input_data == "":
        raise ValueError("Заполните текстовое поле")
    if isinstance(input_data, float):
        raise ValueError("Некорректное значение")
    try:
        int(input_data)
    except:
        raise ValueError("Некорректное значение")
    if input_data <= 0:
        raise ValueError("Некорректное значение")
    elif int(input_data):
        if 1 <= input_data <= 100:
            return input_data*10
        elif 101 <= input_data <= 200:
            return input_data*9
        elif 201 <= input_data <= 300:
            return input_data*8
        else:
            return input_data*7
    else:
        raise ValueError("Некорректное значение")