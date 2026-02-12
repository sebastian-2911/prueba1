"""
fibonacci
"""
tope = int(input("Ingrese el valor hasta el cual desea encontrar la serie de Fibonacci: "))
x0 = 0
x1 = 1
lista = []
while x0 <= tope:
    lista.append(x0)
    x = x0 + x1
    x0 = x1
    x1 = x
print(lista)

