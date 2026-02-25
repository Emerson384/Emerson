def saludar(nombre):
    print("Hola mundo ", nombre)

for numero in range(1,13):
    print(numero)
    print("--------------")
    nombre = input("Ingrese su nombre: ")
    if nombre.lower().strip() == "salir":
        break
    saludar(nombre)

while(True):
    print("Aqui inicia el while")
    nombre = input("Ingrese su nombre: ")

    # lower() Pasar a minisculas
    # upper() Pasar a mayusculas
    # strip() Quitar espacios
    if nombre.lower().strip() == "salir":
        break

    saludar(nombre)