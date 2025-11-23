data = input('Введите числа через пробел: ').split()
print(any((i.isdigit() and int(i)>0) for i in data))
print(all(i.isdigit() for i in data))
print(sorted(data))