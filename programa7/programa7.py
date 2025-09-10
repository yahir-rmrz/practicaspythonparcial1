# hacer un programa que lea una cadena y que muestre en pantalla cuantos numeros tiene, cuantas mayusculas, cuantas minusculas
# y cuantos espacios 



def inicio():
   
  numeros = "0123456789"
  cn = 0
  cmay = 0
  cmin = 0
  ce = 0
  cadena = input('Escribe una cadena: \n')

  for i in cadena:
      if i in numeros:
          cn += 1
      if i == ' ':
          ce += 1
      if ord(i)>=97 and ord(i)<=122:
          cmin +=1
      if ord(i)>=65 and ord(i)<=90:
             cmay += 1
  print(f'Los espacios son: {ce}\n Los numeros: {cn}\n Las mayusculas: {cmay}\n Y las minusculas: {cmin}')

if __name__=='__main__':
       inicio()