class Pabellón:
    def __init__(self, tipo,sala,numero,capacidad,equipamiento,asientos,ventanas,aire_acondicionado,color,monitor,mouse,estado: bool = False):
        self.__tipo = tipo
        self.__sala = sala
        self.__numero = numero
        self.__capacidad = capacidad
        self._equipamiento = equipamiento
        self.__asientos = asientos
        self.__ventanas = ventanas
        self.__aire_acondicionado = aire_acondicionado
        self.__color = color
        self.__monitor = monitor
        self.__mouse = mouse
        self.__estado: bool = estado


    def reservar_pabellón(self):
        self.__estado = True

    def consultar_disponibilidad(self):
        return not self.__estado

    def liberar_pabellón(self):
        self.__estado = False
