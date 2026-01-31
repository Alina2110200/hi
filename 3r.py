start = int(input('Введіть початок діапазону: '))
end = int(input('Введіть кінець діапазону: '))

if start > end:
    start, end = end, start

current = start

while current <= end:
    if current % 3 == 0 and current % 5 == 0:
        print('Fizz Buzz')
    elif current % 3 == 0:
        print('Fizz')
    elif current % 5 == 0:
        print('Buzz')
    else:
        print(current)
    current += 1
