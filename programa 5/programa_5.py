# hacer un programa que lea 10 datos, si el dato es un numero almacenara en un arreglo,
#  si es un caracter o caracteres se metera a una lista, cuando finalice el programa nos mostrara
# cuantos elementos nummericos y cuantos caracteres hay en una estructura.





n = [-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
c = []
v = 0
v2 = 0


while(True):
    d = input('Escribe un dato o numero \n')
    v +=1

    if d.isdigit():
        n[v-1] = int(d)
    elif d.isalpha():
       c.append(d) 
    if v >10:
        break
print(f'el arreglo tiene {v2}')
print(f'La lista tiene {len(c)}')
for i in c:
        if i != -1:
            v2 += 1
print(c)
print(n)


