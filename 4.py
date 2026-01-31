start = int(input('Введіть початок діапазону: '))
end = int(input('Введіть кінець діапазону: '))
step = int(input('Введіть крок: '))

order = input('Оберіть порядок (прямий / зворотний): ')

if step <= 0:
    print('Крок має бути додатним числом')
else:
    if order == 'прямий':
        current = start
        while current <= end:
            print(current)
            current += step

    elif order == 'зворотний':
        current = end
        while current >= start:
            print(current)
            current -= step

    else:
        print('Невірний вибір порядку')
