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
        
        # False = ocupado, True = libre
        self.__estado: bool = estado

    # comprueba si esta disponible, si es asi lo reserva y si no es asi no permite reservar 
    def reservar_pabellón(self):
       if self.__estado == True:
          self.__estado = False
          print("Pabellón reservado correctamente.")
       else:
          print("El pabellón está ocupado.")

    # Consulta la diponibilidad, si es True está libre y  si es False ya lo reservaron
    def consultar_disponibilidad(self):
         if self.__estado == True:
            print("El pabellón está disponible.")
         else:
            print("El pabellón está ocupado.")

    # Desocupa el pabellón para que se pueda volver a usar
    def liberar_pabellón(self):
        self.__estado = True
        print("Pabellón Liberado correctamente.")
