# Учебная подборка: Юрий Большаков | РПО 25/1
# Источник примера (с разрешения автора): https://github.com/setqchpython/numerical_methods/blob/main/practice/practice_13/report.py
from math import sin,cos
x = 1.
for h in [1e-1,1e-2,1e-3,1e-5,1e-8,1e-12]:
    left,center,right = sin(x-h),sin(x),sin(x+h)
    d = [(right-center)/h,(center-left)/h,(right-left)/(2*h)]
    print(h,'ошибки вперёд, назад, центр',*[abs(v-cos(x)) for v in d])
    print('Вклад противоположных ошибок ±1e-6 в центральную разность',1e-6/h)
