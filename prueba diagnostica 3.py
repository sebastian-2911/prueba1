"""
prueba diagnostica 3
"""
suma = {}
ContadorMes = {}

with open("ventas.txt", "r") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if linea == "":
            continue
        partes = linea.split(":")
        mes = partes[0]
        datos = partes[1].split(",")
        dia = int(datos[0])
        venta = float(datos[1])
        if mes in suma:
            suma[mes] += venta
            ContadorMes[mes] += 1
        else:
            suma[mes] = venta
            ContadorMes[mes] = 1
with open("promedio_ventas.txt", "w") as archivo:
    for mes in suma:
        promedio = suma[mes] / ContadorMes[mes]
        archivo.write(f"{mes}: {promedio}\n")



print("Promedio de ventas por mes calculado y guardado en 'promedio_ventas.txt'")
