# date representa una fecha; datetime permite convertir un texto en fecha
from datetime import date, datetime

class Mascota:
    # Constructor: se ejecuta al crear una mascota y guarda sus datos
    def __init__(self, nombre, edad, raza, microchip, animal, peso, color, sexo, fecha_nacimiento, alergia, dueño):
         # El doble guion bajo "__" hace privado cada atributo
        self.__nombre=nombre
        self.__edad=edad
        self.__raza=raza
        self.__animal=animal
        self.__microchip=microchip
        self.__peso=peso
        self.__color=color
        self.__sexo=sexo
        self.__fecha_nacimiento=fecha_nacimiento
        self.__alergia=alergia
        self.__historial = []
        self.__dueño=dueño
        dueño.agregar_mascota(self)

    
    def agregar_cita(self, cita):
        self.__historial.append(cita) 

    # Reemplaza el peso y la alergia por los valores nuevos
    def actualizar_datos(self, nuevo_peso, nueva_alergia):
        self.__peso = nuevo_peso
        self.__alergia = nueva_alergia

     # Calcula la edad en años según la fecha de nacimiento
    def calcular_edad(self):
        # Convierte el texto en una fecha
        nacimiento = datetime.strptime(self.__fecha_nacimiento, "%d/%m/%Y").date()
        hoy = date.today()  # fecha actual
        edad = hoy.year - nacimiento.year   # diferencia de años

        # Si todavía no cumple años este año, se resta uno
        if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
            edad -= 1

        self.__edad = edad  # actualiza el atributo
        return edad         # devuelve el resultado

    # Devuelve el historial de la mascota
    def consultar_historial(self):
        return self.__historial

    # Devuelve el nombre de la mascota
    def get_nombre(self):
        return self.__nombre
