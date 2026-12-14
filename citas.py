class Cita:
    def __init__(self, fecha, hora, motivo, duracion, observacion, paciente, tipo_atencion, veterinario, receta):
        self.__fecha=fecha
        self.__hora=hora
        self.__motivo=motivo
        self.__estado="pendiente"
        self.__duracion=duracion
        self.__observacion=observacion
        self.__paciente=paciente
        self.__tipo_atencion=tipo_atencion
        self.__veterinario=veterinario
        self.__receta=receta

    def Confirmar_cita(self):
        self.__estado= "Confirmada"

    def Cancelar_cita(self):
        self.__estado= "Cancelada"  

    def Modificar_fecha(self,nueva_fecha):
        self.__fecha=nueva_fecha  