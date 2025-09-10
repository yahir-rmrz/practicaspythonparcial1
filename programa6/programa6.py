# hacer un programa que lea nombre, edad y sexo de 5 personas, estos elementos
# tienen que estar dentro de una lista 


def inicio():
    while True:
        c = 0
        n = input('Escribe tu nombre \n')
        e = input('Escribe tu edad \n')
        s = input('Escribe tu sexo \n')
        aux = "nombre: "+n, "edad: "+e, "Sexo: "+s
        per.append(aux)
        c+=1
        if c >= 5:
         break
    print(per)
     
per = []


if __name__=='__main__':
    inicio()


