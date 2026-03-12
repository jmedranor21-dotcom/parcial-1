
try:
    num1 = int(input("ingrese el primer numero entero:"))
    num2 = int(input("ingrese el segundo numero entero:"))
    
    resultado = num1 / num2
    print("el resultado de la division es :", resultado)
    
except ValueError:
    print("error:debe ingresar numeros enteros")
    
except ZeroDivisionError:
    print("error: no se puede dividir entre cero")
    