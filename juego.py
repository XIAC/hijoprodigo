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
    def gastar_todo(self):
        self.dinero = 0
        self.dignidad -=20
        self.hambre += 50
        input("Gastaste todo tu dinero. Presiona enter para terminar...")
        
    def invertir(self):
        self.dinero += 20
        print(f"has invertido sabiamente tu dinero. Dinero actual: {self.dinero}")      
        
    def ahorrar(self):
        print("Estás ahorrando tu dinero.")
        
    def trabajar(self):
        self.dinero += 15
        self.hambre += 5
        print("Trabajaste y ganaste dinero.")
    
    def reflexionar(self):
        if self.hambre > 40:
            self.arrepentimiento += 10
            print("Empiezas a arrepentirte de malas decisiones")

jugador =  HijoProdigo(input("Ingrese su nombre: "))      #guardar lo que se escribe

print(f"{jugador.nombre} ha recibido su herencia") #100            
print(f"Dispone de este monto: {jugador.dinero}")
print(f"Inicia con una dignidad de : {jugador.dignidad}")
print(f"Inicia con un hambre de : {jugador.hambre}")                

while jugador.dinero > 0:
    print("\nSigues viviendo lejos de casa...")
    print("\n¿Que deseas hacer?")
    print("1. Gastarlo todo")
    print("2. Invertir")
    print("3. Ahorrar")
    print("4. Trabajar")
    
    opcion = int(input("Elige una opcion: "))

    if opcion == 1:
        jugador.gastar_todo()
    elif opcion == 2:
        jugador.invertir()
    elif opcion == 3:
        jugador.ahorrar()
    elif opcion == 4:
        jugador.trabajar()
    else:
        print("Opción inválida")

    jugador.reflexionar()

    print(f"\nEstado actual:")
    print(f"Dinero: {jugador.dinero}")
    print(f"Hambre: {jugador.hambre}")
    print(f"Dignidad: {jugador.dignidad}")

print("\nEl dinero se acabó")
print("Nivel de arrepentimiento:", jugador.arrepentimiento) 