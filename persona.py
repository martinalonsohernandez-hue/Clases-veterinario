class Persona:
      # Aqui recibimos los datos de la persona 
     def __init__(self ,nombre, apellido, edad, rut, n_telefono, correo, direccion, altura, peso, nacionalidad, genero ):
        
      # Aqui guardamos los datos de la persona
        self.__nombre  = nombre 
        self.__apellido = apellido
        self.__edad = edad
        self._rut = rut
        self._n_telefono = n_telefono
        self.__correo = correo 
        self.__direccion = direccion 
        self.__altura = altura
        self.__peso = peso 
        self.__nacionalidad = nacionalidad
        self.__genero = genero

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
