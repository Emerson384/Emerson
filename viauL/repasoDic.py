def main ():
    print("INICIO PROGRAMA")
    producto = {} #Diccionario

    nombre = input("Ingrese el nombre del producto:\n")
    precio = float(input("Ingrese el precio:\n"))
    cantidad = int(input("Ingrese la cantidad:\n"))

    producto["Nombre"] = nombre
    producto["Precio"] = precio
    producto["Cantidad"] = cantidad
    print("El diccionario es:", producto)
    print("Finalizo el programa") 

if __name__ == '__main__':
    main()