def notas(nota):

    if nota >= 40 and nota <= 50:
        print("Excelente")
    elif nota >= 30 and nota <=39:
        print("Srobesaliente")
    elif nota <= 29 and nota >= 0:
        print("Reprobado")
    else:
        print("Invalido")

nota = int(input("Ingrese la nota\n"))
notas(50)