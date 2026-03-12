
def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
        return  True
    
    n = int(input("ingrese un numero entero positivo:"))
    while n  <= 0:
        n = int(input("por favor ingresar un numero entero positivo :"))
        
        primos = []
        for i in range(2, n + 1):
            if es_primo(i):
                primos.append(i)
                print(i)
                
        print(f"se encontraron {len(primos)} numeros primos.")
                   