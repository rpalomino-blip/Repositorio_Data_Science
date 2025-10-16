#PROGRAMACIÓN ORIENTADA A OBJETOS

class Automovil:
    #Creamos constructor de la clase
    def __init__(self,aa,pl,col,mar):
        self.año = aa
        self.placa = pl
        self.color = col
        self.marca = mar 
    #Creamos un método
    def encender(self):
        print(f"Encender Vehículo {self.marca} {self.placa}")
    
    def avanzar(self):
        print(f"El automovil {self.marca} {self.placa} está avanzando")
    
    def acelerar(self):
        print(f"El automovil {self.marca} {self.placa} está acelerando")
    
    def frenar(self):
        print(f"El automovil {self.marca} {self.placa} está frenando")
    
#Creamos un objeto
vw = Automovil(1970, "AC-4585", "Amarillo", "Volkswagen")
vw.encender()

tico = Automovil(2000, "AK-8888", "Rojo", "Mercedes")
tico.encender