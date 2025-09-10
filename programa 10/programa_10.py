 # hacer un programa que lea un dato y que lo almacene en una lista respetando su tipo de dato


def validar(c):
    d = 0.0
    e = 0
    try:
        e = int(c)
        return e
    except ValueError:
        print('No es un entero')
       
    try:
        d = float(c)
        return d
    except ValueError:
        print('No es un decimal')
    return c

def leer():
  
    c = input('escribe un dato: \n')
    dato = validar(c)
    lista.append(dato)


lista = []
if __name__=='__main__':
    while(True):
       leer()
       res = input('Deseas otro? s/n')
       if res =='n' or res == 'N':
         print(lista)
         break
