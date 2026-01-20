#Inicio del programa
 
 
#Titulo del programa
print("-----------ARROZ CALIDAD-----------")
print("--programa para compañia arrocera--")
print("-----------David Thompson----------")
#Definición de variables
volumencilin=0
volumencono=0
capacidadsilo=0
volumenarroz=0
radiocilin=0
alturacilin=0
pi=3.1416
radiocono=0
alturacono=0
#Captura de valores
alturacilin=float(input("Indica la altura del cilindro: "))
radiocilin=float(input("Indica el radio del cilindro: "))
alturacono=float(input("Indica la altura del cono: "))
radiocono=float(input("Indica el radio del cono: "))
volumenarroz=float(input("Indica el volumen del arroz: "))
 
#Calculos y procesos
volumencilin=  pi * pow(radiocilin,2) * alturacilin
volumencono= (1/3) * pi * pow(radiocono,2) * alturacono
capacidadsilo= volumencilin + volumencono
if volumenarroz == capacidadsilo:
    print("EL silo está al Limite de su capacidad")
elif volumenarroz >= capacidadsilo * 0.85:
    print("el silo se Encuentra arriba del 85% de su capacidad")
else:
    print("EL sil esta por Debajo de su capacidad")
    
#Retorno de Resultados
 
 
#Fin del Programa
print("Este programa a finalizado")