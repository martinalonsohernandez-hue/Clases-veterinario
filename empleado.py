from persona import Persona #impor de la clase para que no falle
class Empleado(Persona):
    
#definir los atributos en base a la super clase persona colocandodolos en privado con doble guion bajo
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero):
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad)
        self.__año_experiencia = año_experiencia
        self.__horario = horario
        self.__genero = genero
        self.__edad = edad
        self.__rut = rut
        self.__n_telefono = n_telefono
        self.__correo = correo
        self.__dirrecion = dirrecion
        self.__altura = altura
        self.__peso = peso
        self.__nacionalidad = nacionalidad
#definir años de experiencias defenir el return con  el valor de los años de experiencia
    def get_año_experiencia(self):
        return self.__año_experiencia

    def set_año_experiencia(self, valor):
        if valor < 0:
            raise ValueError("El año de experiencia no puede ser negativo.")
        self.__año_experiencia = valor
#definir el horario y hacer cambio de horario
    def get_horario(self):
        return self.__horario

    def set_horario(self, nuevo_horario):
        self.__horario = nuevo_horario
#definir genero
    def get_genero(self):
        return self.__genero

    def set_genero(self, nuevo_genero):
        self.__genero = nuevo_genero
#el return de todos los datos como un "resumen"
    def __str__(self):
        return (
            f"Empleado: {self.get_nombre()} {self.get_apellido()}, Edad: {self.get_edad()}, RUT: {self.get_rut()}, "
            f"Teléfono: {self.get_n_telefono()}, Correo: {self.get_correo()}, Dirección: {self.get_direccion()}, "
            f"Altura: {self.get_altura()}, Peso: {self.get_peso()}, Nacionalidad: {self.get_nacionalidad()}, "
            f"Años de Experiencia: {self.__año_experiencia}, Horario: {self.__horario}, "
            f"Género: {self.__genero}"
        )
