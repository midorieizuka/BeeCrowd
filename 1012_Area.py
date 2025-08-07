pi = 3.14159

A, B, C = [float(x) for x in input().split()]

triangle = (A * C) / 2
circle = pi * (C * C)
trapezium = ((A + B) * C) / 2
square = B * B
rectangle = A * B

print(f"TRIANGULO: {triangle:.3f}")
print(f"CIRCULO: {circle:.3f}")
print(f"TRAPEZIO: {trapezium:.3f}")
print(f"QUADRADO: {square:.3f}")
print(f"RETANGULO: {rectangle:.3f}")