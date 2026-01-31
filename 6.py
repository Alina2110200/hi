A = int(input('Введіть число A: '))
N = int(input('Введіть ступінь N: '))

result = 1
i = 0

while i < N:
    result = result * A
    i += 1

print('Результат:', result)
