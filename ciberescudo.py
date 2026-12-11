# Proyecto Integrador - Avance 
# Nombre: Leandro Saul Taipe Chiliquinga
# Materia: Logica de Programacion

print("=== CIBERESCUDO PY - AVANCE INICIAL ===")
print("")

# 1. Entrada de datos basicos
nombre = input("Ingresa tu nombre: ")
contrasena = input("Ingresa una contrasena de prueba: ")

# 2. Calculo basico de longitud (cantidad de caracteres)
cantidad_caracteres = len(contrasena)
puntos_longitud = cantidad_caracteres * 10

# 3. Salida de resultados por pantalla
print("")
print("--- RESUMEN DEL ANALISIS BASICO ---")
print("Usuario:", nombre)
print("Cantidad de caracteres:", cantidad_caracteres)
print("Puntaje inicial por longitud:", puntos_longitud)