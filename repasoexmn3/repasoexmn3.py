
def validar(a):
    c = 0
    d = 0.0
    try:
        c = int(a)
        print('Es un valor numerico sin decimales. ')
    except ValueError:
        print("No es un valor numerico sin decimasles. ")

    try: 
        d = float(a)
        print('Es un valor numerico con decimales. ')
    except ValueError:
        print("No es un valor numerico sin decimasles. ")



def leer():
    # ord que obtiene el ASCI del caracter
    # isalpha para caracteres
    # isdigit para numeros
    # try para validar 
    a = input('Escribe un dato o valor: \n')
    validar(a)



if __name__=='__main__':
    leer()
    