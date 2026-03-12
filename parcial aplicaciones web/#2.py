
def calcular_descuento(precio, descuento=10):
    precio_final = precio - (precio * descuento / 100)
    return precio_final

total = 0
for i  in range(3):
    precio = float(input(f"ingrese el precio del producto {i+1}: "))
    precio_con_descuento = calcular_descuento(precio)
    total += precio_con_descuento
    print(f"precio con descuento : {precio_con_descuento:.2f}")
    
    
print(f"el valor total a pagar es : {total:.2f}")
