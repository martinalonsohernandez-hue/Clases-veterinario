from empleado import Empleado

class Recepcionista(Empleado):

    # Atributos de la clase
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero):
        
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, año_experiencia, horario, genero)
        

    # Los metodos de la clase
    def agendar_cita(self):
        pass

    def atender_cliente(self):
        pass

    def cancelar_cita(self):
        pass
