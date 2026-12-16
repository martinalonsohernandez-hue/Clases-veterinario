from empleado import Empleado

class Recepcionista(Empleado):

    # Atributos de la clase
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero):
        
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero)


    # el metodo str
    def __str__(self):
        return (
            f"Recepcionista: {self.get_nombre()} {self.get_apellido()}, Edad: {self.get_edad()}, RUT: {self.get_rut()}, "
            f"Teléfono: {self.get_n_telefono()}, Correo: {self.get_correo()}, Dirección: {self.get_direccion()}, "
            f"Altura: {self.get_altura()}, Peso: {self.get_peso()}, Nacionalidad: {self.get_nacionalidad()}, "
            f"Años de Experiencia: {self.get_año_experiencia()}, Horario: {self.get_horario()}, "
            f"Género: {self.get_genero()}"
        )


    # Los metodos de la clase
    def agendar_cita(self, cita):
        pass

    def atender_cliente(self):
        pass

    def cancelar_cita(self, cita):
        pass
