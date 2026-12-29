from empleado import empleado

class Veterinario(empleado):

    # Constructor que recibe los datos del veterinario
    def __init__(self, nombre: str, apellido: str, edad: int, rut: str, n_telefono: str, correo: str, direccion: str, altura: float, peso: float, nacionalidad: str, genero: str, año_experiencia: int, horario: str, citas: list):

        # Utilizamos los datos de la clase Empleado

        super().__init__(nombre, apellido, edad, rut, n_telefono, correo, direccion, altura, peso, nacionalidad, año_experiencia, horario, genero)

        self.__citas: list =[]

    def agregar_cita(self, cita):
        self.__citas.append(cita)

    def registrar_atencion(self, mascota):
        print("Atención registrada")

    # Método para realizar un diagnóstico

    def diagnosticar_mascota(self, mascota):
        print("Diagnóstico realizado")

    # Metodo para recetar medicamentos
    
    def recetar_medicamento(self):
        print("Medicamento recetado")
