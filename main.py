import numpy as np


# Инициализация матрицы
def create_matrix(rows, cols):
    """
    Создает матрицу заданного размера со случайными целыми числами.
    Диапазон чисел выберем от -10 до 10, чтобы были и отрицательные, и четные, и нули.
    """
    # np.random.randint(low, high, size) создает случайные целые числа
    matrix = np.random.randint(-10, 11, size=(rows, cols))
    return matrix


# Поиск первого столбца с нулем
def find_first_zero_col(matrix):
    """
    Возвращает номер первого столбца, содержащего хотя бы один нулевой элемент.
    Если такого нет, возвращает -1.
    """
    rows, cols = matrix.shape
    for j in range(cols):  # Проходим по столбцам
        for i in range(rows):  # Проходим по строкам в текущем столбце
            if matrix[i][j] == 0:
                return j  # Возвращаем индекс столбца (с 0)
    return -1  # Если не нашли


# Вычисление характеристики строки
def calculate_row_characteristic(row):
    """
    Характеристика строки — сумма её отрицательных четных элементов.
    """
    char_sum = 0
    for element in row:
        # Условие: элемент отрицательный И четный
        if element < 0 and element % 2 == 0:
            char_sum += element
    return char_sum


# Сортировка строк по характеристике
def sort_rows_by_characteristic(matrix):
    """
    Сортирует строки матрицы по убыванию их характеристик.
    """
    # Преобразуем матрицу в список строк для удобства сортировки
    rows_list = list(matrix)

    # Сортируем строки
    sorted_rows = sorted(rows_list, key=calculate_row_characteristic, reverse=True)

    # Преобразуем обратно в numpy массив
    sorted_matrix = np.array(sorted_rows)
    return sorted_matrix


#Вывод матрицы
def print_matrix(matrix, title="Матрица"):
    print(f"\n{title}:")
    print(matrix)
    print("-" * 30)

def main():
    # ввод данных
    try:
        m = int(input("Введите количество строк (M): "))
        n = int(input("Введите количество столбцов (N): "))
        if m <= 0 or n <= 0:
            print("Размеры должны быть положительными числами.")
            return
    except ValueError:
        print("Ошибка ввода. Введите целые числа.")
        return

    #Создание и вывод исходной матрицы
    my_matrix = create_matrix(m, n)
    print_matrix(my_matrix, "Исходная матрица")

    #Поиск первого столбца с нулем
    col_index = find_first_zero_col(my_matrix)
    if col_index != -1:
        print(f"Номер первого столбца с нулевым элементом: {col_index + 1}")
    else:
        print("Столбцов с нулевыми элементами не найдено.")

    #Сортировка строк
    sorted_mat = sort_rows_by_characteristic(my_matrix)

    #Вывод результата
    print_matrix(sorted_mat, "Матрица после сортировки строк (по убыванию характеристик)")

    #выведем характеристики строк для проверки
    print("\nПроверка характеристик строк исходной матрицы:")
    for i, row in enumerate(my_matrix):
        char = calculate_row_characteristic(row)
        print(f"Строка {i + 1}: характеристика = {char}")


if __name__ == "__main__":
    main()