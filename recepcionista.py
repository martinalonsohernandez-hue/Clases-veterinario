from empleado import empleado

class Recepcionista(empleado):

    # Atributos de la clase
    def __init__(self, nombre: str, apellido: str, edad: int, rut: str, n_telefono: str, correo: str, direccion: str, altura: float, peso: float, nacionalidad: str, genero: str, año_experiencia: int, horario: str):
        
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, direcion, altura, peso, nacionalidad, año_experiencia, horario, genero)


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
        print(f"La recepcionista {self.get_nombre()} ha agendado una cita.")

    def atender_cliente(self):
        print(f"La recepcionista {self.get_nombre()} está atendiendo a un cliente.")

    def cancelar_cita(self, cita):
        print(f"La recepcionista {self.get_nombre()} ha cancelado una cita.")
