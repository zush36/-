import math

# Метод простой итерации
x = 1.1          # начальное приближение
eps = 1e-5       # точность 10^-5
iter = 0

print("Итерация     x          |x_new - x|")

while True:
    iter += 1
    x_new = 1 / math.sin(x)
    diff = abs(x_new - x)
    
    print(f"{iter:<9} {x:.8f}    {diff:.2e}")
    
    if diff < eps:
        break
    
    x = x_new

print("\nКорень ≈", round(x, 5))
print("Итераций:", iter)