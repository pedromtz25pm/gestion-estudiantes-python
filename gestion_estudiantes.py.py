# ==========================================================
# Actividad Formativa 3
# Herencia en Python
# Sistema de Gestión de Estudiantes
# Autor: Pedro Miguel Martínez Vázquez
# ==========================================================

# ----------------------------------------------------------
# Clase base
# Representa a un estudiante.
# ----------------------------------------------------------

class Estudiante:

    # Constructor
    def __init__(self, nombre, matricula, carrera):
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera

    # Método para mostrar información
    def mostrar_datos(self):
        print("===== DATOS DEL ESTUDIANTE =====")
        print("Nombre:", self.nombre)
        print("Matrícula:", self.matricula)
        print("Carrera:", self.carrera)

# ----------------------------------------------------------
# Clase derivada EstudianteLicenciatura
# Hereda de Estudiante
# ----------------------------------------------------------

class EstudianteLicenciatura(Estudiante):

    def __init__(self, nombre, matricula, carrera, semestre):

        # Llama al constructor de la clase base
        super().__init__(nombre, matricula, carrera)

        self.semestre = semestre

    # Sobrescritura del método
    def mostrar_datos(self):
        super().mostrar_datos()
        print("Semestre:", self.semestre)

    # Método exclusivo
    def realizar_servicio(self):
        print("El estudiante realiza su servicio social.")

# ----------------------------------------------------------
# Clase derivada EstudiantePosgrado
# ----------------------------------------------------------

class EstudiantePosgrado(Estudiante):

    def __init__(self, nombre, matricula, carrera, investigacion):

        super().__init__(nombre, matricula, carrera)

        self.investigacion = investigacion

    # Sobrescritura del método
    def mostrar_datos(self):
        super().mostrar_datos()
        print("Línea de investigación:", self.investigacion)

    # Método exclusivo
    def publicar_articulo(self):
        print("El estudiante publica un artículo científico.")

# ==========================================================
# Programa principal
# ==========================================================

print("===== SISTEMA DE GESTIÓN DE ESTUDIANTES =====")

lic = EstudianteLicenciatura(
    "Pedro Miguel Martínez Vázquez",
    "20260001",
    "Ingeniería en Sistemas",
    8
)

pos = EstudiantePosgrado(
    "María López",
    "20260002",
    "Maestría en Sistemas",
    "Inteligencia Artificial"
)

print()
lic.mostrar_datos()
lic.realizar_servicio()

print()

pos.mostrar_datos()
pos.publicar_articulo()