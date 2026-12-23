# Учебная подборка: Юрий Большаков | РПО 25/1
# Источник примера (с разрешения автора): https://github.com/setqchpython/numerical_methods/blob/main/practice/practice_08/report.py
from timeit import repeat
from statistics import median
from sys import getsizeof
n = 20000
a = list(range(n))
s = set(a)
def loop():
    result = []
    for i in range(n):
        result.append(i*i)
    return result
def comprehension():
    return [i*i for i in range(n)]
assert loop() == comprehension()
for name, fn in [('список',lambda:n in a),('множество',lambda:n in s),('append',loop),('генератор списка',comprehension)]:
    print(name, median(repeat(fn, number=50, repeat=5))*1e6/50, 'мкс')
print('Размер контейнеров в байтах',getsizeof(a),getsizeof(s))
