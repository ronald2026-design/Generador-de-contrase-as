
import subprocess

from generator import generar_contrasena
from validator import validar_configuracion


# COMPONENTE 1: CONFIGURACION

def leer_opcion(pregunta):
    respuestas_validas = ("s", "n")

    while True:
        respuesta = input(pregunta).strip().lower()

        if respuesta not in respuestas_validas:
            print("Ingrese solamente s o n.")
            continue

        return respuesta == "s"


def configurar_contrasena():
    print("\n===================================")
    print("   GENERADOR SEGURO DE CONTRASEÑAS")
    print("===================================")

    try:
        longitud = int(input("\nIngrese la longitud (8-64): "))

        # TUPLA: agrupa las opciones del usuario
        configuracion = (
            longitud,
            leer_opcion("¿Incluir mayusculas? (s/n): "),
            leer_opcion("¿Incluir minusculas? (s/n): "),
            leer_opcion("¿Incluir numeros? (s/n): "),
            leer_opcion("¿Incluir simbolos? (s/n): ")
        )

        return configuracion

    except ValueError:
        print("Error: debe ingresar un numero entero.")
        return None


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

    # INDEXACION Y DESEMPAQUETADO DE LA TUPLA
    longitud = configuracion[0]

    longitud, mayusculas, minusculas, numeros, simbolos = configuracion

    # VALIDACION DE LA CONFIGURACION
    es_valida, mensaje = validar_configuracion(
        longitud,
        mayusculas,
        minusculas,
        numeros,
        simbolos
    )

    print("\nValidacion:", mensaje)

    if not es_valida:
        return

    # GENERACION DE LA CONTRASEÑA
    contrasena = generar_contrasena(
        longitud,
        mayusculas,
        minusculas,
        numeros,
        simbolos
    )

    mostrar_contrasena(contrasena)

    opcion = leer_opcion(
        "\n¿Desea copiar la contraseña? (s/n): "
    )

    if opcion:
        copiar_portapapeles(contrasena)
    else:
        print("La contraseña no fue copiada.")


if __name__ == "__main__":
    main()
