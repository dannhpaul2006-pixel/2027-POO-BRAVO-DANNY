from mascota import Mascota

print("=== Gestión de Mascotas - POO ===\n")

# Primer objeto
mascota1 = Mascota("Dalton", "Perro", 3)
print("Mascota 1:")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Segundo objeto
print("\nMascota 2:")
mascota2 = Mascota("Mishi", "Gato", 2)
mascota2.mostrar_informacion()
mascota2.hacer_sonido()