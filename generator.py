
import secrets
import string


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
