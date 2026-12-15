from empleado import Empleado

class Recepcionista(Empleado):

    # Atributos de la clase
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero):
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero)
        self.__año_experiencia = año_experiencia
        self.__horario = horario
        self.__genero = genero

    # Getters y Setters
    def get_año_experiencia(self):
        return self.__año_experiencia

    def set_año_experiencia(self, valor):
        if valor < 0:
            raise ValueError("El año de experiencia no puede ser negativo.")
        self.__año_experiencia = valor

    def get_horario(self):
        return self.__horario

    def set_horario(self, nuevo_horario):
        self.__horario = nuevo_horario

    def get_genero(self):
        return self.__genero

    def set_genero(self, nuevo_genero):
        self.__genero = nuevo_genero

    # el metodo str
    def __str__(self):
        return (
            f"Recepcionista: {self.get_nombre()} {self.get_apellido()}, Edad: {self.get_edad()}, RUT: {self.get_rut()}, "
            f"Teléfono: {self.get_n_telefono()}, Correo: {self.get_correo()}, Dirección: {self.get_direccion()}, "
            f"Altura: {self.get_altura()}, Peso: {self.get_peso()}, Nacionalidad: {self.get_nacionalidad()}, "
            f"Años de Experiencia: {self.__año_experiencia}, Horario: {self.__horario}, "
            f"Género: {self.__genero}"
        )

    # Los metodos de la clase
    def agendar_cita(self):
        pass

    def atender_cliente(self):
        pass

    def cancelar_cita(self):
        pass
