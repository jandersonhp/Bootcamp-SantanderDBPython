print("Frutas".center(20, "="))
frutas = ["laranja", "maca", "uva"]
print(frutas)

print("Letras".center(20, "="))
letras = list("python")
print(letras)

print("Números".center(20, "="))
numeros = list(range(10))
print(numeros)

print("Carro".center(20, "="))
carro = ["Ferrari", "F8", 4200000, 2020, 2900, "São Paulo", True]
print(carro)

print("Matriz".center(20, "="))
matriz = [
    [1, "a", 2],
    ["b", 3, 4],
    [6, 5, "c"]
]
print(matriz)

print("Iterar Lista".center(20, "="))
carros = ["gol", "celta", "palio"]

for carro in carros:
    print(carro)

print("Enumerate".center(20, "="))
for indice, carro in enumerate(carros):
    print(f"{indice}: {carro}")

print("Filtro V1".center(20, "="))
numeros = [1, 30, 21, 2, 9, 65, 34]
impar = []
par = []

for numero in numeros:
    if numero % 2 == 0:
        par.append(numero)
    else:
        impar.append(numero)

print(numeros)
print(par)
print(impar)

print("Filtro V2".center(20, "="))
numeros = [1,30,21,2,9,65,34]

pares, impares = (
    [n for n in numeros if n %2==0],
    [n for n in numeros if n %2!=0]
)

print(numeros)
print(f"Pares: {pares}")
print(f"Impares: {impares}")

print("Modif. Val. V1".center(20, "="))
quadrado = []
for numero in numeros:
    quadrado.append(numero ** 2)

print(quadrado)

print("Modif. Val. V2".center(20,"="))
quadrado = [n ** 2 for n in numeros]
print(quadrado)