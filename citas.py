class Cita:
    # Constructor: guarda los datos al crear una cita
    def __init__(self, fecha, hora, motivo, duracion, observacion, paciente, tipo_atencion, veterinario, receta):
        # Atributos privados "__"
        self.__fecha=fecha
        self.__hora=hora
        self.__motivo=motivo
        self.__estado="pendiente"   # toda cita parte pendiente
        self.__duracion=duracion
        self.__observacion=observacion
        self.__paciente=paciente
        self.__tipo_atencion=tipo_atencion
        self.__veterinario=veterinario
        self.__receta=receta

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