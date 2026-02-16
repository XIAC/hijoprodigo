class hijoprodigo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0
    def gastar_todo(self):
        self.dinero = 0
        self.dignidad -= 20
        self.hambre += 50
    def invertir(self):
        self.dinero += 20
        print(f"has invertido sabiamente tu dinero : {self.dinero}")
    def ahorrar(self):
        self.dinero += 20
    def trabajar(self):
        self.dinero += 15
    def reflexionar(self):
        if self.hambre > 40:
            self.arrepentimiento += 10
jugador = hijoprodigo(input("ingrese su nombre: "))
print(f"{jugador.nombre} ha recibido su herencia")
print(f"dispone de este monto: {jugador.dinero}")
print(f"incia con una dignidad de : {jugador.dignidad}")
print(f"incia con un hambre de : {jugador.hambre}")
while jugador.dinero > 0:
    print("sigues viviendo lejos de casa…")
    jugador.gastar_todo()
    jugador.reflexionar()
    print("el dinero se acabo")
print("su nivel de arrepentimiento esta en :", jugador.arrepentimiento)
opcion = int(input("elige una opcion: "))
if opcion == 1:
    jugador.gastar_todo()
elif opcion == 2:
    jugador.invertir()
elif opcion == 3:
    jugador.ahorrar()
else:
    print("esta opcion es invalida")
