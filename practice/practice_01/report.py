# Учебная подборка: Юрий Большаков | РПО 25/1
# Источник примера (с разрешения автора): https://github.com/setqchpython/numerical_methods/blob/main/practice/practice_01/report.py
from math import pi, fsum
def check(name, value, exact):
    err = abs(value - exact)
    print(name, value, 'абсолютная', err, 'относительная', err / abs(exact) if exact else None)
check('π', 3.14, pi)
check('0.1 + 0.2', .1 + .2, .3)
x = [1e-6] * 1_000_000
total = 0.0
for v in x:
    total += v
check('Последовательная сумма', total, 1)
check('fsum', fsum(x), 1)
assert fsum(x) == 1
