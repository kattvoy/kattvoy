class Estudiantes:
    def __init__(self, nombre, edad, carrera, promedio, semestre):
        self.__nombre = nombre
        self.__edad = edad
        self.__carrera = carrera
        self.__promedio = promedio
        self.__semestre = semestre
        
     def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    def get_carrera(self):
        return self.__carrera

    def get_promedio(self):
        return self.__promedio

    def get_semestre(self):
        return self.__semestre    