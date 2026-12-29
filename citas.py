class Cita:
    # Constructor: guarda los datos al crear una cita
    def __init__(self, fecha: str, hora: str, motivo: str, estado: str, duracion: str, observacion: str, paciente: object, tipo_atencion: str, veterinario: object, receta: str):
        # Atributos privados "__"
        self.__fecha: str=fecha
        self.__hora: str=hora
        self.__motivo: str=motivo
        self.__estado: str="pendiente"   # toda cita parte pendiente
        self.__duracion: str=duracion
        self.__observacion: str=observacion
        self.__paciente: object=paciente
        self.__tipo_atencion: str=tipo_atencion
        self.__veterinario: object=veterinario
        self.__receta: str=receta

        paciente.agregar_cita(self)
        veterinario.agregar_cita(self)
        
    # Cambia el estado de la cita a confirmada
    def Confirmar_cita(self, pabellon):
        self.__estado = "Confirmada"
        pabellon.reservar_pabellón()

     # Cambia el estado de la cita a cancelada
    def Cancelar_cita(self, pabellon):
        self.__estado = "Cancelada"
        pabellon.liberar_pabellón() 

      # Reemplaza la fecha anterior por la nueva
    def Modificar_fecha(self,nueva_fecha):
        self.__fecha=nueva_fecha  
