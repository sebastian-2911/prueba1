"""
Docstring for Untitled-1
"""

x=int(input("ingrese el numero al cual le desea encontrar los numeros primos"))
lista=[]
for i in range(1, x + 1):
    if x % i == 0:
        lista.append(i)
print(lista)
