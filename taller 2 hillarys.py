# 1.
# a = [7,3,9,5,9]
# print (a[0])
# print(a[3])
# print(a[len(a)-1])

# el ultimo indice es len(a)-1 por que comienza desde 0


2. 
notas = [12,8,15,19,10,14]
contador = 0
for i in range(len(notas)):
    if notas[i] >= 14:
        contador = contador +1
print("cantidad de notas >= 14:", contador)  


3.
edades = [0,0,0,0,0]
edades = [21,18,30,25,19]
for i in range(len(edades)):
    print("indice", i , "valor", edades[i])
    
    
4.
nombres = ["Ana", "Luis", "Mar", "Sofi"]
nombres[2] = "Maria"
print(nombres)          


5.
arr = [10,20,30,40, None]
posicion = 2
nuevaposicion = 25

for i in range(len(arr)-1, posicion, -1):
    arr[i] = arr[i-1]
    print("paso", len(arr)-1, arr)
    
arr[posicion] = nuevaposicion
print("resultado", arr)


6.
arr = [4,6,8,10,12]
posicion = 2

print("inicio:", arr)
for i in range(posicion, len(arr)-1):
    arr[i] = arr[i+1]
    print("vamos a mover indice {i+1} a {i}: {arr}")
    
arr[-1] = None
print("fin de todo:", arr)        



7.
datos = [7,2,9,4,2]
buscar = 2
encontrado = False

for i in range(len(datos)):
    if datos [i] == buscar:
        print("encontrado en indice: {i}")
        encotrado = True
        break
        
if not encontrado:
    print("No encontrado") 
    
    
    
8.
a = [5,1,4,2]
n = len(a)
print("esatdo inicial:", a)
for i in range(n -1):
    for j in range(n-1-i):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] =a[j + 1], a[j]
    print("despues de la pasada {i+1}: {a}")
print("arreglo ordenado:", a)  



10.
a = [9,7,8,3]
print("inicial", a)

for i in range(1, len(a)):
    actual =a[i]
    j= i -1
    desplazamientos = 0
    
    # desplazamos hacia la derecha todos los numeros mayores que actual.
    while j >= 0 and a[j] > actual:
        a[j + 1] = a[j]
        j -= 1
        desplazamientos +=1
        
    #insertar actual en el hueco donde va
    a[j + 1] = actual
    print("i = {i}, actual={actual}, desplazamintos={desplazamientos}, arreglo={a}")
    
print("ordenado", a)


9.
a = [3,2,4,1,5]
comparaciones = 0
intercambios = 0
n = len(a)
for i in range(n-1):
    hubo_cambio = False
    for j in range(n-1-i):
        comparaciones +=1
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
            intercambios += 1
            hubo_cambio = True
    if not hubo_cambio:
        break
print("comparaciones:", comparaciones)
print("intercambio:", intercambios)
print("fin:",a)            
                             