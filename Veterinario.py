from Empleado import Veterinario

class Veterinario(Empleado):
    def __init__(self, nombre, apellido, edad, rut, n_telefono, correo, direccion, altura, peso, nacionalidad, año_experiencia, horario, genero):
        super().__init__(nombre)
        super().__init__(apellido)
        super().__init__(edad)
        super().__init__(rut)
        super().__init__(n_telefono)
        super().__init__(correo)
        super().__init__(direccion)
        super().__init__(altura)
        super().__init__(peso)
        super().__init__(nacionalidad)
        super().__init__(año_experiencia)
        super().__init__(horario)
        super().__init__(genero)

    def registrar_atencion(self):
        print("Atención registrada")

    def diagnosticar_mascota(self):
        print("Diagnóstico realizado")

    def recetar_medicamento(self):
        print("Medicamento recetado")