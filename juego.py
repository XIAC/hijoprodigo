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
class HijoProdigo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0

    def mostrar_estado(self):
        print(f"\n--- Estado de {self.nombre} ---")
        print(f" Dinero: {self.dinero} | Hambre: {self.hambre}")
        print(f" Dignidad: {self.dignidad} | Arrepentimiento: {self.arrepentimiento}")
        print("-" * 30)

    def gastar_todo(self):
        print(f"{self.nombre} ha derrochado toda su herencia en fiestas.")
        self.dinero = 0
        self.dignidad -= 20
        self.hambre += 50

    def invertir(self):
        if self.dinero >= 10:
            self.dinero += 20
            print(f"Has invertido sabiamente. Tu dinero crece.")
        else:
            print("No tienes suficiente dinero para invertir.")

    def ahorrar(self):
        
        self.dinero += 5
        self.dignidad += 5
        print(f"Has guardado un poco de dinero.")

    def trabajar(self):
        self.dinero += 15
        self.hambre += 10 # Trabajar da hambre
        self.dignidad += 10
        print(f"🔨 Trabajo duro... ganaste dinero pero te dio hambre.")

    def reflexionar(self):
        # Aumentamos esta funcion por que es importante reflexionar al final de cada turno
        if self.hambre > 40:
            self.arrepentimiento += 10
            print("El hambre te hace reflexionar sobre tus acciones...")
        if self.dinero == 0:
            print("Te has quedado sin dinero.")

# --- Lógica del Juego ---

jugador = HijoProdigo(input("Ingrese su nombre: "))
print(f"Bienvenido, {jugador.nombre}. Has recibido tu herencia.")

while jugador.dinero > 0 and jugador.hambre < 100:
    jugador.mostrar_estado()
    
    print("¿Qué deseas hacer?")
    print("1. Invertir")
    print("2. Ahorrar")
    print("3. Trabajar")
    print("4. Gastar todo (Fin del juego económico)")
    
    try:
        opcion = int(input("Elige una opción (1-4): "))
        
        if opcion == 1:
            jugador.invertir()
        elif opcion == 2:
            jugador.ahorrar()
        elif opcion == 3:
            jugador.trabajar()
        elif opcion == 4:
            jugador.gastar_todo()
        else:
            print("Opción no válida.")
            
        # Llamamos a reflexionar
        jugador.reflexionar()
        
    except ValueError:
        print("Error: Por favor ingresa un número.")

# Fin del juego
print("\n=== FIN DEL CAMINO ===")
if jugador.arrepentimiento > 50:
    print(f"{jugador.nombre} regresa a casa arrepentido.")
else:
    print(f"{jugador.nombre} terminó en la ruina y sin arrepentimiento.")