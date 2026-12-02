
class Estudiante:
    def __init__(self, nombre, materia, semestre):
        self.nombre = nombre
        self.materia = materia
        self.semestre = semestre
    def estudiar(self):
        return f"{self.nombre} esta estudiando para sus exámenes del semestre {self.semestre}."
    def presentar_materia(self):
        return f"{self.nombre} cursa la materia de {self.materia}, y va en el semestre {self.semestre}."
estudiante1 = Estudiante("Danny Bravo", "Programación Orientada a Objetos", 2)
estudiante2 = Estudiante("Jorge Sanchez", "Fundamento de programación", 1)
print("=== Estudiante 1 ===")
print(estudiante1.presentar_materia())
print(estudiante1.estudiar())
print()
print("=== Estudiante 2 ===")
print(estudiante2.presentar_materia())
print(estudiante2.estudiar())
