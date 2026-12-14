class Pabellón:
    # Constructor: inicializa los datos del pabellón. Por defecto empieza libre (False).
    def __init__(self, tipo, sala, numero, capacidad, equipamiento, asientos, ventanas, aire_acondicionado, color, monitor, mouse, estado: bool = False):
        
        # atributos privados (__), características físicas del lugar
        self.__tipo = tipo
        self.__sala = sala
        self.__numero = numero
        self.__capacidad = capacidad
        
        # atributo paquete (_)
        self._equipamiento = equipamiento
        
        # atributos privados (__), más características físicas del lugar
        self.__asientos = asientos
        self.__ventanas = ventanas
        self.__aire_acondicionado = aire_acondicionado
        self.__color = color
        self.__monitor = monitor
        self.__mouse = mouse
        
        # False = libre, True = ocupado
        self.__estado: bool = estado

    # Marca el pabellón como ocupado
    def reservar_pabellón(self):
        self.__estado = True

    # Devuelve True si está libre y False si ya lo reservaron
    def consultar_disponibilidad(self):
        return not self.__estado

    # Desocupa el pabellón para que se pueda volver a usar
    def liberar_pabellón(self):
        self.__estado = False
