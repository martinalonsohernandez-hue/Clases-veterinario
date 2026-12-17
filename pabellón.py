class Pabellón:
    # Constructor: inicializa los datos del pabellón. Por defecto empieza libre (False).
    def __init__(self, tipo: str, sala: str, numero: int, capacidad: str, equipamiento: str, asientos: str, ventanas: str, aire_acondicionado: str, color: str, monitor: int, mouse: int, estado: bool = False):
        
        # atributos privados (__), características físicas del lugar
        self.__tipo: str = tipo
        self.__sala: str = sala
        self.__numero: int = numero
        self.__capacidad: str = capacidad
        
        # atributo paquete (_)
        self._equipamiento: str = equipamiento
        
        # atributos privados (__), más características físicas del lugar
        self.__asientos: str = asientos
        self.__ventanas: str = ventanas
        self.__aire_acondicionado: str = aire_acondicionado
        self.__color: str = color
        self.__monitor: int = monitor
        self.__mouse: int = mouse
        
        # False = ocupado, True = libre
        self.__estado: bool = estado

    # comprueba si esta disponible, si es asi lo reserva y si no es asi no permite reservar 
    def reservar_pabellón(self):
       if self.__estado: bool == True:
          self.__estado: bool = False
          print("Pabellón reservado correctamente.")
       else:
          print("El pabellón está ocupado.")

    # Consulta la diponibilidad, si es True está libre y  si es False ya lo reservaron
    def consultar_disponibilidad(self):
         if self.__estado: bool == True:
            print("El pabellón está disponible.")
         else:
            print("El pabellón está ocupado.")

    # Desocupa el pabellón para que se pueda volver a usar
    def liberar_pabellón(self):
        self.__estado: bool = True
        print("Pabellón Liberado correctamente.")
