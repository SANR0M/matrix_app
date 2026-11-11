import numpy as np


menu_text = '''
1. Ввод размера массива
2. Создание массива
3. Просмотр массива
4. Выполнение функций
5. Выход
Ваш ввод: '''
mini_menu_text = '''
1. Вручную
2. Автоматически
3. Назад
Ваш ввод: '''
functions_text = '''
а) Среднее арифметическое каждого столбца
б) Деление всех элементов на наибольший по модулю
в) Поменять местами первую и последнюю строки
г) Найти строку с наибольшей суммой элементов
д) Найти номер строки с максимальным средним арифметическим
е) Назад
Ваш ввод: '''


def create_array_auto(height, width):
    result = np.random.randint(0,101,(height, width))
    return result


def create_array_manual(height, width):
    result = np.zeros((height, width), dtype=int)
    for i in range(height):
        for j in range(width):
            while True:
                value = input(f'Введите элемент [{i}][{j}]: ').strip()
                try:
                    value = int(value)
                    result[i][j] = value
                    break
                except ValueError:
                    print('Значение должно быть целым числом.')
    return result


def column_means(array):
    means = np.mean(array, axis=0)
    return means


def divide_by_max_abs(array):
    max_abs = np.argmax(np.abs(array))
    divisor = array.flat[max_abs]
    if divisor == 0:
        return None
    return array/divisor


def swap_first_last_rows(array):
    copy = array.copy()
    copy[[-1, 0]] = copy[[0, -1]]
    return copy


def row_with_max_sum(array):
    sums = np.sum(array, axis=1)
    return np.argmax(sums)


def row_with_max_mean(array):
    means = np.mean(array, axis=1)
    return np.argmax(means)


def main():
    height = None
    width = None
    array = None
    while True:
        choice = input(menu_text).strip()
        if choice == '1':
            try:
                new_height = input('Введите высоту: ').strip()
                try:
                    new_height = int(new_height)
                except ValueError:
                    raise ValueError('Высота должна быть целым числом.')
                if new_height <= 0:
                    raise ValueError('Высота должна быть положительным целым числом.')
                new_width = input('Введите ширину: ').strip()
                try:
                    new_width = int(new_width)
                except ValueError:
                    raise ValueError('Ширина должна быть целым числом.')
                if new_width <= 0:
                    raise ValueError('Ширина должна быть положительным целым числом.')
                height, width = new_height, new_width
                print(f'Размер сохранён: высота {height}, ширина {width}')
                array = None
            except ValueError as error:
                print(error)
        elif choice == '2':
            if height is None or width is None:
                print('Сначала введите размер.')
                continue
            else:
                sub = input(mini_menu_text).strip()
                if sub == '1':
                    array = create_array_manual(height, width)
                    print('Массив создан.')
                elif sub == '2':
                    array = create_array_auto(height, width)
                    print('Массив создан.')
                elif sub == '3':
                    continue
                else:
                    print('Неверный ввод.')
        elif choice == '3':
            if array is None:
                print('Сначала создайте массив.')
            else:
                print(array)
        elif choice == '4':
            if array is None:
                print('Сначала создайте массив.')
            else:
                sub = input(functions_text).strip()
                if sub == 'а':
                    for number, column in enumerate(column_means(array), 1):
                        print(f'Столбец {number}: {column}')
                elif sub == 'б':
                    result = divide_by_max_abs(array)
                    if result is None:
                        print('Все элементы нулевые, деление невозможно')
                    else:
                        array = result
                        print(array)
                elif sub == 'в':
                    array = swap_first_last_rows(array)
                    print(array)
                elif sub == 'г':
                    num = row_with_max_sum(array)
                    print(f'Номер строки с наибольшей суммой: {num+1}')
                    print(f'Сама строка: {array[num]}')
                    print(f'Сумма строки: {array[num].sum()}')
                elif sub == 'д':
                    num = row_with_max_mean(array)
                    print(f'Номер строки с наибольшим средним арифметическим: {num + 1}')
                    print(f'Сама строка: {array[num]}')
                    print(f'Среднее арифметическое строки: {array[num].mean()}')
                elif sub == 'е':
                    continue
                else:
                    print('Неверный ввод.')
        elif choice == '5':
            print('До свидания!')
            print('Увидимся! До встречи!')
            print('Программа закрыта.')
            break
        else:
            print('Неверный ввод.')


main()