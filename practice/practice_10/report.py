# Учебная подборка: Юрий Большаков | РПО 25/1
# Источник примера (с разрешения автора): https://github.com/setqchpython/numerical_methods/blob/main/practice/practice_10/report.py
import numpy as np
A = np.array([[5.,1,1],[1,6,2],[0,1,4]])
b = np.array([7.,9.,5.])
d = A.diagonal()
B = np.eye(3)-A/d[:,None]
rho = max(abs(np.linalg.eigvals(B)))
print('Спектральный радиус',rho)
for start in [0.,5.,-10.]:
    x = np.full(3,start)
    for k in range(1,501):
        x = B@x + b/d
        r = np.linalg.norm(A@x-b,np.inf)
        if r < 1e-10:
            break
    print(start,k,x,r)
    assert r < 1e-10
