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
    
      def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_carrera(self, carrera):
        self.__carrera = carrera

    def set_promedio(self, promedio):
        if 0 <= promedio <= 10:
            self.__promedio = promedio
        else:
            print("Promedio inválido")

    def set_semestre(self, semestre):
        self.__semestre = semestre

    def subir_semestre(self):
        self.__semestre += 1
        print("Semestre actualizado")
        
    def mejorar_promedio(self, puntos):
        nuevo_promedio = self.__promedio + puntos
        if nuevo_promedio > 10:
            self.__promedio = 10
        else:
            self.__promedio = nuevo_promedio
        print("Promedio actualizado")
    
     def info(self):
        return f"Nombre: {self.__nombre}, Edad: {self.__edad}, Carrera: {self.__carrera}, Promedio: {self.__promedio}, Semestre: {self.__semestre}"
    
    
    
est1 = Estudiante("Valeria", 17, "Ingenieria", 8.5, 2)

print("Datos iniciales:")
print(est1.info())


est1.subir_semestre()
est1.mejorar_promedio(1.0)

print("\nDespués de cambios:")
print(est1.info())
