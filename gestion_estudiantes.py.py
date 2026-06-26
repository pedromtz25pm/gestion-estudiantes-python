# ==========================================
# Sistema de Gestión de Estudiantes
# Actividad Formativa 2
# ==========================================

# Clase Estudiante
class Estudiante:

    # Constructor
    def __init__(self, nombre, matricula, carrera):
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera

    # Método para mostrar información
    def mostrar_datos(self):
        print("----- DATOS DEL ESTUDIANTE -----")
        print("Nombre:", self.nombre)
        print("Matrícula:", self.matricula)
        print("Carrera:", self.carrera)

    # Método para actualizar carrera
    def actualizar_carrera(self, nueva_carrera):
        self.carrera = nueva_carrera
        print("Carrera actualizada correctamente.")


# Programa principal
print("SISTEMA DE GESTIÓN DE ESTUDIANTES")

# Instanciación de objetos
estudiante1 = Estudiante(
    "Pedro Martínez",
    "20260001",
    "Ingeniería en Sistemas"
)

estudiante2 = Estudiante(
    "María López",
    "20260002",
    "Administración"
)

# Uso de métodos
estudiante1.mostrar_datos()
print()

estudiante2.mostrar_datos()
print()

# Actualizar información
estudiante2.actualizar_carrera("Contabilidad")
print()

estudiante2.mostrar_datos()