def validar_configuracion(longitud, mayusculas,
                          minusculas, numeros, simbolos):

    if not isinstance(longitud, int):
        return False, "La longitud debe ser un numero entero."

    if longitud < 8 or longitud > 64:
        return False, "La longitud debe estar entre 8 y 64."

    if not any([mayusculas, minusculas, numeros, simbolos]):
        return False, "Seleccione al menos un tipo de caracter."

    return True, "Configuracion valida."