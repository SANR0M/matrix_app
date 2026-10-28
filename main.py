menu_text = '''
1. Ввод размера массива
2. Создание массива
3. Просмотр массива
4. Выполнение функций
5. Выход
Ваш ввод: '''


def main():
    while True:
        choice = input(menu_text).strip()
        if choice == '1':
            print('Пункт 1 пока не готов')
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