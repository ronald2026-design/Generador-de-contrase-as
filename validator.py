
# COMPONENTE 2: VALIDACION DE CONFIGURACION

def validar_configuracion(longitud, mayusculas,
                          minusculas, numeros, simbolos):

    # TUPLA: establece los limites permitidos
    limites = (8, 64)

    # VALIDACION DEL TIPO DE DATO
    if not isinstance(longitud, int) or isinstance(longitud, bool):
        return False, "La longitud debe ser un numero entero."

    # INDEXACION DE TUPLA Y CONDICIONAL
    if longitud < limites[0] or longitud > limites[1]:
        return False, "La longitud debe estar entre 8 y 64."

    # DICCIONARIO: organiza las opciones del usuario
    opciones = {
        "mayusculas": mayusculas,
        "minusculas": minusculas,
        "numeros": numeros,
        "simbolos": simbolos
    }

    # VALIDACION DE LOS VALORES DEL DICCIONARIO
    for categoria, seleccionada in opciones.items():

        if not isinstance(seleccionada, bool):
            return False, "Las opciones deben ser verdaderas o falsas."

    # LISTA: almacena las categorias seleccionadas
    categorias_seleccionadas = []

    for categoria, seleccionada in opciones.items():

        if seleccionada:
            categorias_seleccionadas.append(categoria)

    # TUPLA: convierte las categorias seleccionadas
    categorias_seleccionadas = tuple(categorias_seleccionadas)

    # COMPROBACION DE OPCIONES
    if len(categorias_seleccionadas) == 0:
        return False, "Seleccione al menos un tipo de caracter."

    return True, "Configuracion valida."
