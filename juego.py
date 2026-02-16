class HijoProdigo: 
    def _init_(self, nombre):
        self.nombre = nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0 

    def gastar_todo(self):
        self.dinero -= 30
        self.dignidad -= 20
        self.hambre += 20
        print("Has gastado dinero en fiestas...")

    def invertir(self):
        self.dinero += 20
        print("Has invertido sabiamente.")

    def ahorrar(self):
        self.dinero += 10
        print("Has ahorrado dinero.")

    def trabajar(self):
        self.dinero += 15
        self.hambre += 10
        print("Has trabajado duro.")

    def reflexionar(self):
        if self.hambre > 40:
            self.arrepentimiento += 10


jugador = HijoProdigo(input("Ingrese su nombre: "))

print(f"{jugador.nombre} ha recibido su herencia")
print(f"Dinero inicial: {jugador.dinero}")

while jugador.dinero > 0:
    print("\n¿Qué deseas hacer?")
    print("1. Gastar en fiestas")
    print("2. Invertir")
    print("3. Ahorrar")
    print("4. Trabajar")

    opcion = int(input("Elige una opción: "))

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

    print(f"Dinero: {jugador.dinero}")
    print(f"Hambre: {jugador.hambre}")
    print(f"Dignidad: {jugador.dignidad}")
    print(f"Arrepentimiento: {jugador.arrepentimiento}")

print("El dinero se acabó.")
print("Nivel final de arrepentimiento:", jugador.arrepentimiento)