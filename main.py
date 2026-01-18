# ==========================================
# Programa que demuestra Programación Orientada a Objetos en Python
# Conceptos: Clases, Objetos, Herencia, Encapsulación y Polimorfismo
# ==========================================

# -------- CLASE BASE --------
class Persona:
    def __init__(self, nombre, edad):
        # Atributos públicos
        self.nombre = nombre
        self.edad = edad

    # Método público
    def presentarse(self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."


# -------- CLASE DERIVADA (HERENCIA) --------
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        # Llamada al constructor de la clase base
        super().__init__(nombre, edad)

        # Atributo privado (ENCAPSULACIÓN)
        self.__carrera = carrera

    # Método para acceder al atributo privado (getter)
    def get_carrera(self):
        return self.__carrera

    # Método sobrescrito (POLIMORFISMO)
    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.__carrera}."


# -------- FUNCIÓN PRINCIPAL --------
def main():
    # Creación de objetos (INSTANCIAS)
    persona1 = Persona("Carlos", 40)
    estudiante1 = Estudiante("María", 20, "Ingeniería en Sistemas")

    # Uso de métodos
    print(persona1.presentarse())
    print(estudiante1.presentarse())

    # Uso de encapsulación
    print("Carrera del estudiante:", estudiante1.get_carrera())


# -------- EJECUCIÓN DEL PROGRAMA --------
if __name__ == "__main__":
    main()
