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
        self.nombre =  nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0 

    def gastar_todo(self):
        self.dinero = 0
        self.dignidad -= 20
        self.hambre += 20
        print("¡Lo has gastado todo en una gran fiesta!")
        
    def gastar_poco(self):
        # Nueva opción para no perder el juego de inmediato
        if self.dinero >= 20:
            self.dinero -= 20
            self.dignidad -= 5
            print("Gastaste algo de dinero en diversiones.")
        else:
            print("No tienes suficiente dinero para gastar.")

    def invertir(self):
        # Añadimos riesgo: Invertir cuesta dinero primero
        if self.dinero >= 10:
            self.dinero += 20 
            print(f"Has invertido sabiamente. Tu dinero ahora es: {self.dinero}")      
        else:
            print("No tienes fondos suficientes para invertir.")

    def ahorrar(self):
        # Ahorrar no debería generar dinero de la nada, tal vez solo evita gastar
        # O podríamos simular intereses pequeños
        self.dinero += 5
        print("Has guardado algunas monedas. Ganaste intereses.")
        
    def trabajar(self):
        self.dinero += 15
        self.hambre += 10 # MEJORA: Trabajar da hambre
        self.dignidad -= 5 # MEJORA: Trabajar para otros baja un poco la dignidad (contexto histórico)
        print("Trabajaste duro. Ganaste dinero pero tienes más hambre.")
    
    def reflexionar(self):
        # Muestra el estado actual
        print(f"\n--- ESTADO DE {self.nombre.upper()} ---")
        print(f"Dinero: {self.dinero} | Dignidad: {self.dignidad}")
        print(f"Hambre: {self.hambre} | Arrepentimiento: {self.arrepentimiento}")
        
        if self.hambre > 40 or self.dinero < 10:
            self.arrepentimiento += 10
            print("Te sientes mal por tus decisiones...")

# --- PROGRAMA PRINCIPAL ---

jugador = HijoProdigo(input("Ingrese su nombre: ")) 

print(f"\n{jugador.nombre} ha recibido su herencia.")           
print("Comienza la aventura...")

# El bucle continúa mientras tenga dinero Y no haya muerto de hambre
while jugador.dinero > 0 and jugador.hambre < 100:
    
    print("\n¿Qué deseas hacer?")
    print("1. Gastar todo (Fiesta desenfrenada)")
    print("2. Gastar un poco")
    print("3. Invertir")
    print("4. Trabajar")
    print("5. Reflexionar (Ver estado)")
    
    try:
        opcion = int(input("Elige una opción (número): "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        continue
    if opcion == 1:
        jugador.gastar_todo()
    elif opcion == 2:
        jugador.gastar_poco()
    elif opcion == 3:
        jugador.invertir()
    elif opcion == 4:
        jugador.trabajar()
    elif opcion == 5:
        jugador.reflexionar()
    else:
        print("Opción no válida.")

    # Chequeo automático de reflexión al final de cada turno
    if jugador.hambre > 50:
        print("¡Tu estómago ruge!")

# --- FIN DEL JUEGO ---
print("\n" + "="*30)
if jugador.hambre >= 100:
    print("HAS MUERTO DE HAMBRE.")
elif jugador.dinero <= 0:
    print("TE HAS QUEDADO SIN DINERO.")
    print("Has tocado fondo.")

print(f"Nivel final de arrepentimiento: {jugador.arrepentimiento}")
if jugador.arrepentimiento > 20:
    print("Final: Decides volver a casa de tu padre.")
else:
    print("Final: Sigues vagando por el mundo.")