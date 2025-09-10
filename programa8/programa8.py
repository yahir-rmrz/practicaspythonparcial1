# hacer un programa que en una lista se introduzca cadenas  de carracteres con las siguientes restricciones:
# 1- Las cadenas no deben tener espacios. 2- La cadena solo puede tener mayuscula la primer letra.
# # 3- Obligatoriamente debe de tener todas las vocales.
# El programa no termina hasata que la lista tenga 5 elementos.

def inicio():
    a = "abcdefghijklmnopqrstuvwxyz"
    co = 0
    l =[]
   
    while(True):
        c = input('Escribe una cadena: \n')
        for i in c[1:]:
            if i in a:
                co +=1 
                l.append(c)
            else:
                print('no hay minusculas')
        if co <= 5:
            print(l)
            break



if __name__=='__main__':
    inicio()
