
import secrets
import string


# COMPONENTE 3: GENERACION SEGURA

def generar_contrasena(longitud, mayusculas,
                       minusculas, numeros, simbolos):

    # DICCIONARIO: almacena las categorias y sus caracteres
    grupos_caracteres = {
        "mayusculas": (mayusculas, string.ascii_uppercase),
        "minusculas": (minusculas, string.ascii_lowercase),
        "numeros": (numeros, string.digits),
        "simbolos": (simbolos, "!@#$%&*?+-_")
    }

    # TUPLA: obtiene las categorias disponibles
    categorias_validas = tuple(grupos_caracteres.keys())

    # DICCIONARIO: organiza las opciones seleccionadas
    opciones = {
        "mayusculas": mayusculas,
        "minusculas": minusculas,
        "numeros": numeros,
        "simbolos": simbolos
    }

    # LISTAS: almacenan las categorias y caracteres
    categorias_seleccionadas = []
    caracteres = []
    contrasena = []

    # RECORRIDO DEL DICCIONARIO
    for categoria, habilitada in opciones.items():

        # OPERADOR NOT IN: verifica la categoria
        if categoria not in categorias_validas:
            raise ValueError("Categoria no valida.")

        if habilitada:

            # APPEND: agrega la categoria seleccionada
            categorias_seleccionadas.append(categoria)

            # GET: obtiene los datos del diccionario
            datos = grupos_caracteres.get(categoria)

            # INDEXACION DE TUPLA
            conjunto = datos[1]

            # EXTEND: incorpora los caracteres a la lista
            caracteres.extend(conjunto)

            # APPEND: agrega un caracter obligatorio
            contrasena.append(secrets.choice(conjunto))

    # VALIDACION DE CATEGORIAS
    if len(categorias_seleccionadas) == 0:
        raise ValueError(
            "Debe seleccionar al menos una categoria."
        )

    # OPERADOR IN: comprueba las categorias seleccionadas
    for categoria in categorias_seleccionadas:
        if categoria in grupos_caracteres:
            print("Categoria incorporada:", categoria)

    # CICLO WHILE: completa la longitud solicitada
    while len(contrasena) < longitud:
        contrasena.append(secrets.choice(caracteres))

    # MEZCLA ALEATORIA
    secrets.SystemRandom().shuffle(contrasena)

    # CONVERSION DE LISTA A CADENA
    resultado = "".join(contrasena)

    # RETORNO DEL RESULTADO
    return resultado
