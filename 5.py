start = int(input('Введіть початок діапазону: '))
end = int(input('Введіть кінець діапазону: '))

if start > end:
    start, end = end, start

product = 1
found = False
current = start

while current <= end:
    if current % 4 == 0 and current % 6 != 0:
        product *= current
        found = True
    current += 1

if found:
    print('Добуток чисел:', product)
else:
    print('Немає чисел, які діляться на 4, але не діляться на 6')

