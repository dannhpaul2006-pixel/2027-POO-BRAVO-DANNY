# Sistema de Gestión de Mascotas - Programación Tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    print("=== Registro de Mascota ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")
    return nombre, especie, edad

# Función para mostrar los datos registrados
def mostrar_mascota(nombre, especie, edad):
    print("\n=== Datos de la Mascota ===")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("============================")

# Programa principal
print("Sistema desarrollado con Programación Tradicional\n")
nom, esp, ed = registrar_mascota()
mostrar_mascota(nom, esp, ed)