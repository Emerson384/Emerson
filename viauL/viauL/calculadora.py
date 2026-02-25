#Función para calculadora

def calcular(valor1, valor2, parametro):

    resultado = 0

    if parametro == "+":
        resultado = valor1 + valor2
    elif parametro == "-":
        resultado = valor1 - valor2
    elif parametro == "*":
        resultado = valor1 * valor2
    elif parametro == "/":
        resultado = valor1 / valor2
    else:
        print("El parametro ingresado no es valido.")
        #return "SI"

    print("El resultado de la operacón es: ", resultado)
    #return "OK"
    
numero1 = 0
numero2 = 0
parametro = ""


mensaje = """
    Ingrese el simbolo de la operación que quiere realizar:
    Sumar: +
    Restar: -
    Multiplicación: *
    Dividir: /
"""
# variable_salida = "SI"

""" while(variable_salida != "OK"):
   parametro = input(mensaje)
   variable_salida = calcular(numero1,numero2,parametro) """

for i in range(1,3):
    numero1 = int(input("Ingrese un número: "))
    numero2 = int(input("Ingrese el segundo número a operar: "))
    parametro = input(mensaje)

    calcular(numero1, numero2, parametro)