n = int(input("ingresa el numro de obreros:"))

for i in  range (1, n + 1):
    print(f"/nobreros{i}")

    horas = float(input("ingresa las horas trabajadas:"))

    if horas <= 40:
        salario = horas * 20 
    else:
        extra = horas - 40
        salario = (40 * 20) + (extra * 25)

    print("salario semanal:",salario)    