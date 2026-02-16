
class HijoProdigo : 
    def __init__(self, nombre):
        self.nombre =  nombre
        self.dinero = 100
        self.dignidad = 50
        self.hambre = 0
        self.arrepentimiento = 0 

    def gastar_poco(self):
        print("\n--- Saliste de fiesta, pero con moderación ---")
        self.dinero -= 20
        self.dignidad -= 5
        self.hambre += 10
    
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

jugador =  HijoProdigo(input("Ingrese su nombre: "))      

print(f"{jugador.nombre} ha recibido su herencia")           
print(f"Dispone de este monto: {jugador.dinero}")
print(f"Incia con una dignidad de : {jugador.dignidad}")
print(f"Incia con un hambre de : {jugador.hambre}")                

while jugador.dinero > 0:
    print("“Sigues viviendo lejos de casa…”")
    # jugador.dinero -= 10  
    jugador.gastar_todo() 
    jugador.reflexionar()
    
print("El dinero se acabo")              
print("Su nivel de arrepentimiento esta en :" , jugador.arrepentimiento)      
                
            
opcion = int(input("Elige una opcion: "))
if opcion == 1:
    jugador.gastar_todo()
elif opcion == 2:
    jugador.invertir()
elif opcion == 3:
    jugador.ahorrar()
elif opcion == "4":
    jugador.gastar_poco()
else:
    print("Esta opcion es invalida")   