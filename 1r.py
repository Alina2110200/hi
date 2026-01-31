nm1 = int(input('введите число'))
nm2 = int(input('введите второе число'))

while nm1 <= nm2:
    if nm1 %7 ==0:
        print(nm1)
    else:
        print('не кратно 7')