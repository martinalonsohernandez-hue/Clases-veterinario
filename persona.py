class Persona:
      # Aqui recibimos los datos de la persona 
     def __init__(self ,nombre: str, apellido: str, edad: int, rut: str, n_telefono: str, correo: str, direccion: str, altura: float, peso: float, nacionalidad: str, genero: str ):
        
      # Aqui guardamos los datos de la persona
        self.__nombre: str  = nombre 
        self.__apellido: str = apellido
        self.__edad: int = edad
        self._rut: str = rut
        self._n_telefono: str = n_telefono
        self.__correo: str = correo 
        self.__direccion: str = direccion 
        self.__altura: float = altura
        self.__peso: float = peso 
        self.__nacionalidad: str = nacionalidad
        self.__genero: str = genero

     def get_nombre(self):
        return self.__nombre

     def get_apellido(self):
        return self.__apellido

     def get_edad(self):
        return self.__edad

     def get_rut(self):
        return self._rut

     def get_n_telefono(self):
        return self._n_telefono

     def get_correo(self):
        return self.__correo

     def get_direccion(self):
        return self.__direccion

     def get_altura(self):
        return self.__altura

     def get_peso(self):
        return self.__peso

     def get_nacionalidad(self):
        return self.__nacionalidad

     def get_genero(self):
        return self.__genero
