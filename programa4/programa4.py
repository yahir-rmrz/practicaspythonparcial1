
# hacer un  programa que lea 10 numeros y los almacene en una lista

a = []
s = 0
n = 0
numeros = "1, 2, 3 ,4 , 5, 6, 7, 8, 9, 0"
while(n < 10):
    b =  input('Escribe un numero \n')
    x = 0
    for i in b:
        if i in numeros:
      
     #if (ord(i) >= 48 and ord(i) <= 57):
          x += 1
    if len(b) == x:
         a.append(int(b))
         n +=1
    else:
         print('El valor no es un numero')
   
for i in a:
    print(i)
    s+= i
print(f"La suma es {s}")