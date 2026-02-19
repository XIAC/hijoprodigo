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
    def mostrar_estado(self):
        print(f"\n📊 Estado de {self.nombre}:")
        print(f"   💰 Dinero: {self.dinero}")
        print(f"   🎖️  Dignidad: {self.dignidad}")
        print(f"   🍗 Hambre: {self.hambre}")
        print(f"   😔 Arrepentimiento: {self.arrepentimiento}\n")
        
    def gastar_todo(self):
        self.dinero = 0
        self.dignidad -= 20
        self.hambre += 50
        print("🎉 Gastaste todo en fiestas...")
        
    def invertir(self):
        self.dinero += 20
        print(f"📈 Has invertido sabiamente. Dinero actual: {self.dinero}")
        
    def ahorrar(self):
        self.dinero += 20
        print(f"🏦 Has ahorrado. Dinero actual: {self.dinero}")
        
    def trabajar(self):
        self.dinero += 15
        self.hambre += 5
        print("💼 Trabajaste duro...")
        
    def reflexionar(self):
        if self.hambre > 40:
            self.arrepentimiento += 10
            print("🤔 Estás reflexionando sobre tus decisiones...")

# Inicio del juego
jugador = HijoProdigo(input("Ingrese su nombre: "))

print(f"\n🎭 {jugador.nombre} ha recibido su herencia de 100 monedas")
jugador.mostrar_estado()

# Bucle principal del juego
while jugador.dinero > 0 and jugador.arrepentimiento < 50:
    print("=" * 40)
    print("¿Qué deseas hacer?")
    print("1. Gastar todo en fiestas")
    print("2. Invertir")
    print("3. Ahorrar")
    print("4. Trabajar")
    print("5. Ver mi estado")
    
    try:
        opcion = int(input("\nElige una opción (1-5): "))
    except ValueError:
        print("⚠️  Opción inválida")
        continue
    
    if opcion == 1:
        jugador.gastar_todo()
    elif opcion == 2:
        jugador.invertir()
    elif opcion == 3:
        jugador.ahorrar()
    elif opcion == 4:
        jugador.trabajar()
    elif opcion == 5:
        jugador.mostrar_estado()
        continue
    else:
        print("⚠️  Opción inválida")
        continue
    
    jugador.reflexionar()
    jugador.mostrar_estado()

# Fin del juego
print("\n" + "=" * 40)
if jugador.arrepentimiento >= 50:
    print(f"🏠 {jugador.nombre} ha decidido volver a casa arrepentido...")
else:
    print("💸 ¡Te quedaste sin dinero!")
    
jugador.mostrar_estado()