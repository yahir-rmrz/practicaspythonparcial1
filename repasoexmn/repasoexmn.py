# instrucciones de entrada y salida
# print() o print(f)
#prnt('hola mundo')
#print(f'hols mundo numeros {10}')
# entrada datos
#input('escribe un numero') # se introducen solo letras
# casting para comvertir a valores especificos
#f = float(input('escribe un numero con decimales'))
#a = 0
#a = int(input('escribe un numero'))
#c= 120


#hacer un programa que lea un nombre y precio de un producto, el programa calculara el costo y precio de venta.
#El costo involucra el 12% y el IVA el 16%

# for i in range(1,5) rango de valor inicial hasta el numero final del rango elegido sin incluirlo
while(True): #ciclo infinito
 n = input('Escribe el nombre del producto: \n')
 p = 0.0
 p = float(input('Escribe e [recio del producto: \n'))
 costo = p * 1.12
 IVA = costo * 1.16
 (print(f'Producto: {n} \nCosto de venta: {costo:.2f} \nEl precio total es: {IVA:.2f}'))
 
 
 res = input('Deseas consultar otro producto? Y/N: \n')

 if(res =='n' or res=='N'):
    break 