# hijo prodigo en POO

class HijoProdigo:

    def __init__(self, nombre):
        self.nombre = nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0

    # -------- METODOS --------

    def gastar_todo(self):
        print("Te fuiste de Fiestuki ")
        self.dinero = 0
        self.dignidad -= 20
        self.hambre += 40
        print("Gastaste todo tu dinero en diversión y excesos.")
        print("Ahora te sientes más vacío que antes...")


    def invertir(self):
        print("Invertiste tu dinero ")
        self.dinero += 30
        self.dignidad += 10
        print("La inversión salió bien y ganaste algo extra.")
        
    def ahorrar(self):
        print("Decidiste ahorrar ")
        self.dignidad += 5
        print("Te sientes orgulloso por ser responsable.")
        
    def trabajar(self):
        print("Trabajaste duro ")
        self.dinero += 20
        self.hambre += 15
        print("Ganaste algo de dinero, pero estás cansado y hambriento.")

    def reflexionar(self):
        print(" Te sentaste a pensar en tu vida...")
        if self.hambre > 40:
            self.arrepentimiento += 20
            print("El hambre te hace pensar en tu hogar...")
            print("Empiezas a sentir arrepentimiento ")
        else:
            print("Aún no sientes suficiente necesidad de volver.")

    def mostrar_estado(self):
        print("\nEstado actual:")
        print("Dinero:", self.dinero)
        print("Dignidad:", self.dignidad)
        print("Hambre:", self.hambre)
        print("Arrepentimiento:", self.arrepentimiento)


# -------- PROGRAMA PRINCIPAL --------

nombre = input("Ingrese su nombre : ")
hijo = HijoProdigo(nombre)

while hijo.dinero > 0:

    print("\nSigues viviendo lejos de casa...")
    hijo.mostrar_estado()

    print("\n1. Gastar todo")
    print("2. Invertir")
    print("3. Ahorrar")
    print("4. Trabajar")
    print("5. Reflexionar")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        hijo.gastar_todo()
    elif opcion == "2":
        hijo.invertir()
    elif opcion == "3":
        hijo.ahorrar()
    elif opcion == "4":
        hijo.trabajar()
    elif opcion == "5":
        hijo.reflexionar()
    else:
        print("Opción inválida")

    # Restar 10 monedas cada ciclo
    hijo.dinero -= 10

print("\nTe quedaste sin dinero  no debiste hacerlo insensato ")
print("Fin del juego .")
