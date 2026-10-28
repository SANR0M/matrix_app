menu_text = '''
1. Ввод размера массива
2. Создание массива
3. Просмотр массива
4. Выполнение функций
5. Выход
Ваш ввод: '''


def main():
    height = None
    width = None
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
            except ValueError as error:
                print(error)
        elif choice == '2':
            print('Пункт 2 пока не готов')
        elif choice == '3':
            print('Пункт 3 пока не готов')
        elif choice == '4':
            print('Пункт 4 пока не готов')
        elif choice == '5':
            print('До свидания!')
            print('Программа закрыта.')
            break
        else:
            print('Неверный ввод.')


main()