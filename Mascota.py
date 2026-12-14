from datetime import date, datetime

class Mascota:
    def __init__(self, nombre, edad, raza, microchip, animal, peso, color, sexo, fecha_nacimiento, alergia):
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

    def actualizar_datos(self, nuevo_peso, nueva_alergia):
        self.__peso = nuevo_peso
        self.__alergia = nueva_alergia

    def calcular_edad(self):
        nacimiento = datetime.strptime(self.__fecha_nacimiento, "%d/%m/%Y").date()
        hoy = date.today()
        edad = hoy.year - nacimiento.year

        if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
            edad -= 1

        self.__edad = edad
        return edad

    def consultar_historial(self):
        return self.__historial