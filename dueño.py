from persona import persona #el import de la super clase

#definir atributos que hereda de la super clase persona
class Dueño(Persona):
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad, genero):
        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, dirrecion, altura, peso, nacionalidad)
        self.__genero = genero
#definir genero
    def get_genero(self):
        return self.__genero

    def set_genero(self, nuevo_genero):
        self.__genero = nuevo_genero
#el return o resumen de los datros otorgados
    def __str__(self):
        return (
            f"Dueño: {self.get_nombre()} {self.get_apellido()}, Edad: {self.get_edad()}, RUT: {self.get_rut()}, "
            f"Teléfono: {self.get_n_telefono()}, Correo: {self.get_correo()}, Dirección: {self.get_direccion()}, "
            f"Altura: {self.get_altura()}, Peso: {self.get_peso()}, Nacionalidad: {self.get_nacionalidad()}, Género: {self.__genero}"
        )
# definicion de metos como lo es pedir citas registrar su mascota y consultar sus citas
    def pedir_cita(self):
        print(f"El dueño {self.get_nombre()} está solicitando una cita.")

    def registrar_mascota(self, mascota):
        print(f"El dueño {self.get_nombre()} ha registrado a la mascota: {mascota.get_nombre()}.")

    def consultar_citas(self):
        print(f"El dueño {self.get_nombre()} está consultando sus citas.")
