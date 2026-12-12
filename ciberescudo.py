# Proyecto Integrador: CiberEscudo PY
# Evaluador de contraseñas, generador de clave segura y detector básico de phishing

import random

# Tupla con símbolos especiales permitidos
simbolos_validos = ("!", "@", "#", "$", "%", "&", "*", "_", "-")

# Tupla con dominios o enlaces inseguros frecuentes en phishing
enlaces_sospechosos = (".xyz", ".top", ".tk", "bit.ly", "tinyurl", "http://")

# Lista de palabras clave usadas en mensajes falsos (phishing)
palabras_phishing = [
    "urgente", "bloqueada", "verifica tu cuenta", "premio", "ganaste",
    "haz clic aqui", "haz clic aquí", "contraseña", "suspendida",
    "banco", "actualizar datos", "oferta limitada"
]

# Diccionario con los niveles de seguridad para contraseñas
niveles_contrasena = {
    0: "MUY DÉBIL - Vulnerable a ataques.",
    1: "DÉBIL - Aumenta la longitud y mezcla caracteres.",
    2: "MEDIA - Aceptable, puede mejorar con símbolos.",
    3: "MEDIA-ALTA - Buena seguridad para cuentas generales.",
    4: "ALTA - Excelente, cumple todos los criterios."
}

# Diccionario con los mensajes de alerta para phishing
niveles_phishing = {
    "BAJO": "No se encontraron señales claras de phishing.",
    "MEDIO": "Precaución: El mensaje tiene al menos una señal sospechosa.",
    "ALTO": "PELIGRO: Alta probabilidad de phishing. No abras enlaces."
}


# Función para analizar la seguridad de una contraseña
def evaluar_contrasena(contrasena):
    tiene_longitud = len(contrasena) >= 8
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_simbolo = False

    # Recorremos cada carácter de la contraseña
    for caracter in contrasena:
        if caracter.isupper():
            tiene_mayuscula = True
        elif caracter.islower():
            tiene_minuscula = True
        elif caracter.isdigit():
            tiene_numero = True
        elif caracter in simbolos_validos:
            tiene_simbolo = True

    # Calculamos el puntaje según los criterios cumplidos
    puntaje = 0
    if tiene_longitud:
        puntaje = puntaje + 1
    if tiene_mayuscula and tiene_minuscula:
        puntaje = puntaje + 1
    if tiene_numero:
        puntaje = puntaje + 1
    if tiene_simbolo:
        puntaje = puntaje + 1

    print("\n--- Resultado del análisis de contraseña ---")
    print("Puntaje obtenido:", puntaje, "de 4")
    print("Nivel:", niveles_contrasena[puntaje])

    # Recomendaciones si le falta algún requisito
    if not tiene_longitud:
        print("- Debe tener al menos 8 caracteres.")
    if not (tiene_mayuscula and tiene_minuscula):
        print("- Combina letras mayúsculas y minúsculas.")
    if not tiene_numero:
        print("- Agrega al menos un número.")
    if not tiene_simbolo:
        print("- Agrega al menos un símbolo especial:", simbolos_validos)


# Función para generar una contraseña segura aleatoria
def generar_contrasena(longitud):
    letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
    letras_mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numeros = "0123456789"
    simbolos = "".join(simbolos_validos)

    # Lista base asegurando al menos un carácter de cada tipo
    caracteres_clave = [
        random.choice(letras_minusculas),
        random.choice(letras_mayusculas),
        random.choice(numeros),
        random.choice(simbolos)
    ]

    todos_caracteres = letras_minusculas + letras_mayusculas + numeros + simbolos

    # Bucle for para completar la longitud solicitada
    for _ in range(longitud - 4):
        caracteres_clave.append(random.choice(todos_caracteres))

    random.shuffle(caracteres_clave)
    clave_generada = "".join(caracteres_clave)

    print("\n--- Contraseña segura generada ---")
    print("Nueva contraseña:", clave_generada)
    print("Longitud:", len(clave_generada), "caracteres")


# Función para detectar señales de phishing en un texto o enlace
def analizar_phishing(mensaje):
    texto = mensaje.lower()
    alertas = []

    # Buscamos palabras sospechosas dentro del mensaje
    for palabra in palabras_phishing:
        if palabra in texto:
            alertas.append("Palabra sospechosa: " + palabra)

    # Buscamos enlaces o dominios inseguros
    for enlace in enlaces_sospechosos:
        if enlace in texto:
            alertas.append("Enlace sospechoso: " + enlace)

    cantidad = len(alertas)

    if cantidad == 0:
        riesgo = "BAJO"
    elif cantidad == 1:
        riesgo = "MEDIO"
    else:
        riesgo = "ALTO"

    print("\n--- Resultado del detector de phishing ---")
    print("Nivel de riesgo:", riesgo)
    print("Diagnóstico:", niveles_phishing[riesgo])

    if cantidad > 0:
        print("Señales encontradas:")
        for item in alertas:
            print("-", item)


# Función principal con el menú del programa
def menu_principal():
    print("==========================================")
    print("       BIENVENIDO A CIBERESCUDO PY        ")
    print("==========================================")
    nombre = input("Ingresa tu nombre: ")

    while True:
        print("\nHola", nombre, "- Selecciona una opción:")
        print("1. Evaluar una contraseña")
        print("2. Generar una contraseña segura")
        print("3. Analizar mensaje o enlace sospechoso (Phishing)")
        print("4. Salir")

        opcion = input("Opción (1-4): ")

        if opcion == "":
            print("Debes escribir una opción válida.")
            continue

        if opcion == "1":
            clave = input("\nIngresa la contraseña a evaluar: ")
            if clave == "":
                print("La contraseña no puede estar vacía.")
                continue
            evaluar_contrasena(clave)

        elif opcion == "2":
            largo_texto = input("\n¿De cuántos caracteres quieres la contraseña? (mínimo 8, ej. 12): ")
            if largo_texto.isdigit():
                largo = int(largo_texto)
                if largo >= 8:
                    generar_contrasena(largo)
                else:
                    print("Debe ser de al menos 8 caracteres para ser segura.")
            else:
                print("Debes ingresar un número válido.")

        elif opcion == "3":
            texto = input("\nPega el mensaje o enlace a revisar: ")
            if texto == "":
                print("El mensaje no puede estar vacío.")
                continue
            analizar_phishing(texto)

        elif opcion == "4":
            print("\nGracias por usar CiberEscudo PY,", nombre)
            break

        else:
            print("Opción incorrecta. Intenta de nuevo.")


# Ejecución del programa
menu_principal()