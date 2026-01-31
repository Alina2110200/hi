start = int(input('Введіть початок діапазону: '))
end = int(input('Введіть кінець діапазону: '))


if start > end:
    start, end = end, start


print('Усі числа діапазону:')
current = start
while current <= end:
    print(current, end=' ')
    current += 1
print()


print('Усі числа діапазону в спадному порядку:')
current = end
while current >= start:
    print(current, end=' ')
    current -= 1
print()


print('Усі числа, кратні 7:')
current = start
while current <= end:
    if current % 7 == 0:
        print(current, end=' ')
    current += 1
print()

count = 0
current = start
while current <= end:
    if current % 5 == 0:
        count += 1
    current += 1
print('Кількість чисел, кратних 5:', count)

