def main():
    print("INICIO EL PROGRAMA")
    notas = [] #Lista

    try:
        for i in range(1,4):
            print("Paso;", i)
            nota = float(input("Ingrese la nota:\n"))
            notas.append(nota)
            if nota < 3.0:
                print("Reprobado")
            elif nota < 4.0:
                print("Aceptable")
            else:
                print("Excelente")

        print("Estas son las notas:", notas)

        tamanoLista = len(notas)
        contador = 0
        sumaNotas = 0
        while(contador < tamanoLista):
            notaWhile = notas[contador]
            sumaNotas += notaWhile
            contador += contador + 1
        promedio = sumaNotas/tamanoLista
        print("Su promedio es:", promedio)
    #except ValueError:
        #print("Falle por tipo de datos")
    except Exception as e:
        print("El programa fallo por otro problema", e)
    finally:
        print("El programa finalizo")

if __name__ == "__main__":
    main()