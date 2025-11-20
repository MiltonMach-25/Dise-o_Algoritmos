# parte de la funcion con programacion dinamica
def contar_formas_escalera(n):
    if n <= 0:
        return 1
    if n == 1:
        return 1
    if n == 2:
        return 2

    tabla = [0] * (n + 1)

    tabla[0] = 1
    tabla[1] = 1
    tabla[2] = 2

    i = 3
    while i <= n:
        tabla[i] = tabla[i-1] + tabla[i-2] + tabla[i-3]
        i += 1

    return tabla[n]


# parte donde saco todas las combinaciones posibles
def combos_escalera(meta, actual, guardadas):
    suma = sum(actual)

    if suma == meta:
        guardadas.append(tuple(actual))
        return

    if suma > meta:
        return

    for paso in (1, 2, 3):
        actual.append(paso)
        combos_escalera(meta, actual, guardadas)
        actual.pop()


# parte que pide los datos y muestra todo
num = int(input("numero de escalones: ").strip())

total = contar_formas_escalera(num)

formas = []
combos_escalera(num, [], formas)

print()
print("formas distintas:", total)
print()
print("lista de formas:")
for f in formas:
    print(f)
