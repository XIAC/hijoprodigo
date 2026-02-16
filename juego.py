# #hijo prodigo
# nombre = input("Ingrese su nombre: ") #guardar lo que se escribe
# #variables
# dinero = 100
# dignidad = 50
# hambre = 0

# print(f"{nombre} ha recibido su herencia") #100
# print ("Que desea hacer con su herencia?")
# print ("1. Gastarlo todo en fiestas")
# print ("2. Invertir")
# print ("3. Ahorrar")

# opcion = int(input("Elige una opcion: "))
# if opcion == 1:
#     dinero = 0
#     dignidad -=20
#     hambre += 50
# elif opcion == 2:
#     dinero +=20
# elif opcion == 3:
#     print("Muy bien usted esta ahorrando") 
# else:
#     print("Esta opcion es invalida")      
    
# # gastar(dinero, dignidad)
# # trabajar(dinero, hambre)
# def gastar(dinero, dignidad):
#     dinero -= 30
#     dignidad -=10
#     return dinero, hambre

# def trabajar(dinero, hambre):
#     dinero += 15
#     hambre += 5
#     return dinero, hambre
    
# #bucle
# while dinero > 0:
#     print("“Sigues viviendo lejos de casa…”")
#     dinero -= 10
# -------------OBJETOS
# HijoProdigo
# Debe incluir:
# Atributos:
# nombre
# dinero
# dignidad
# hambre
# arrepentimiento
class HijoProdigo : 
    def __init__(self, nombre):
        self.nombre =  nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento =0 
# gastar_todo()
# invertir()
# ahorrar()
# trabajar()
# reflexionar()
    def gastar_fiesta(self):
        self.dinero -= 50
        self.dignidad -=20
        self.hambre += 50
        if self.dinero <= 0:
            print(f"{jugador.nombre} ,te quedaste sin dinero, tu dignidad es {self.dignidad}, y tu hambre es: {self.hambre}")
        else:
            print(f"{jugador.nombre} ,te estas quedando sin dinero, tienes {self.dinero} en dinero, tu dignidad es {self.dignidad}, y tu hambre es: {self.hambre}") 
        
    def invertir(self):
        self.dinero += 20
        print(f"has invertido sabiamente, tu dinero es: {self.dinero}")      
        
    def ahorrar(self):
        self.dinero += 20
        print(f"has ahorrado, tu dinero es: {self.dinero}")
        
    def trabajar(self):
        self.dinero += 15
        print(f"estas trabajando! tu dinero es: {self.dinero}")
    
    def reflexionar(self):
        if self.hambre > 40:
            self.arrepentimiento += 10
            print(f"Es bueno que reflexiones, tu arrepetimiento es: {self.arrepentimiento}")

jugador =  HijoProdigo(input("Ingrese su nombre: "))      #guardar lo que se escribe

print(f"{jugador.nombre} ,eres el hijo menor y acabas de recibir tu herencia!!") #100            
print(f"Dispone de este monto: {jugador.dinero}")
print(f"Incia con una dignidad de : {jugador.dignidad}")
print(f"Incia con un hambre de : {jugador.hambre}")                

while jugador.dinero > 0:

    # -----preguntamos que desea hacer?
    print ("Que desea hacer con su herencia?")
    print ("1. Gastarlo en fiestas")
    print ("2. Invertir")
    print ("3. Ahorrar")
    print ("4. Trabajar")
    opcion = int(input("Elige una opcion: "))

    if opcion == 1:
        jugador.gastar_fiesta()
    elif opcion == 2:
        jugador.invertir()
    elif opcion == 3:
        jugador.ahorrar()
    elif opcion == 4:
        jugador.trabajar()
    else:
        print("Esta opcion es invalida")   
print("Deberias regresar a casa :( ")  
 
                
            
