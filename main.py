
import secrets
import string
import subprocess


# COMPONENTE 1: CONFIGURACION
def configurar_contrasena():
    print("\n===================================")
    print("   GENERADOR SEGURO DE CONTRASEÑAS")
    print("===================================")

    try:
        longitud = int(input("\nIngrese la longitud (8-64): "))

        mayusculas = input("¿Incluir mayusculas? (s/n): ").lower() == "s"
        minusculas = input("¿Incluir minusculas? (s/n): ").lower() == "s"
        numeros = input("¿Incluir numeros? (s/n): ").lower() == "s"
        simbolos = input("¿Incluir simbolos? (s/n): ").lower() == "s"

        return longitud, mayusculas, minusculas, numeros, simbolos

    except ValueError:
        print("Error: debe ingresar un numero entero.")
        return None


# COMPONENTE 2: VALIDACION
def validar_configuracion(longitud, mayusculas,
                          minusculas, numeros, simbolos):

    if longitud < 8 or longitud > 64:
        return False, "La longitud debe estar entre 8 y 64."

    if not any([mayusculas, minusculas, numeros, simbolos]):
        return False, "Seleccione al menos un tipo de caracter."

    return True, "Configuracion valida."


# COMPONENTE 3: GENERACION SEGURA
def generar_contrasena(longitud, mayusculas,
                       minusculas, numeros, simbolos):

    caracteres = ""
    contrasena = []

    if mayusculas:
        caracteres += string.ascii_uppercase
        contrasena.append(secrets.choice(string.ascii_uppercase))

    if minusculas:
        caracteres += string.ascii_lowercase
        contrasena.append(secrets.choice(string.ascii_lowercase))

    if numeros:
        caracteres += string.digits
        contrasena.append(secrets.choice(string.digits))

    if simbolos:
        conjunto_simbolos = "!@#$%&*?+-_"
        caracteres += conjunto_simbolos
        contrasena.append(secrets.choice(conjunto_simbolos))

    while len(contrasena) < longitud:
        contrasena.append(secrets.choice(caracteres))

    secrets.SystemRandom().shuffle(contrasena)

    return "".join(contrasena)


# COMPONENTE 4: VISUALIZACION
def mostrar_contrasena(contrasena):
    print("\n===================================")
    print("       CONTRASEÑA GENERADA")
    print("===================================")
    print(contrasena)


# COMPONENTE 5: COPIAR AL PORTAPAPELES
def copiar_portapapeles(contrasena):
    try:
        subprocess.run(
            ["clip.exe"],
            input=contrasena,
            text=True,
            check=True
        )
        print("Contraseña copiada correctamente.")

    except Exception as error:
        print("Error al copiar:", error)


# COMPONENTE 6: PROGRAMA PRINCIPAL
def main():

    configuracion = configurar_contrasena()

    if configuracion is None:
        return

    longitud, mayusculas, minusculas, numeros, simbolos = configuracion

    es_valida, mensaje = validar_configuracion(
        longitud, mayusculas, minusculas, numeros, simbolos
    )

    print("\nValidacion:", mensaje)

    if not es_valida:
        return

    contrasena = generar_contrasena(
        longitud, mayusculas, minusculas, numeros, simbolos
    )

    mostrar_contrasena(contrasena)

    opcion = input("\n¿Desea copiar la contraseña? (s/n): ").lower()

    if opcion == "s":
        copiar_portapapeles(contrasena)


if __name__ == "__main__":
    main()
