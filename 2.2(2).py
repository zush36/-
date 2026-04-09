import math

a = 1.0
b = 2.0
eps = 1e-4

while (b - a) > eps:
    c = (a + b) / 2
    left = c - eps
    right = c + eps
    
    if math.sin(left) < math.sin(right):
        a = c
    else:
        b = c

x = (a + b) / 2

print(f"x = {x:.4f}")
print(f"sin(x) = {math.sin(x)}")