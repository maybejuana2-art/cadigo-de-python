n = int(input("ingresa el numero de vendedores:"))
 
for i in range (1, n + 1):
    print(f"/nvendedor {i}")

    sueldo_base = float(input("ingresa el sueldo base:"))

    v1 =float(input("ingresa ventana 1:"))
    v2 =float(input("ingresa ventana 2:"))
    v3 =float(input("ingresa ventana 3:"))

total_ventanas = v1 + v2 + v3 
comision = total_ventanas * 0.10
total_pagar = sueldo_base + comision

print("total de ventas:",total_ventanas)
print("comision:",comision)
print("total a pagar:",total_pagar)