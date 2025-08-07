a, b, c = input().split()
code_1 = int(a)
unit_1 = int(b)
price_1 = float(c)
x, y, z = input().split()
code_2 = int(x)
unit_2 = int(y)
price_2 = float(z)
total_1 = unit_1 * price_1
total_2 = unit_2 * price_2
total = total_1 + total_2
print(f"VALOR A PAGAR: R$ {total:.2f}")