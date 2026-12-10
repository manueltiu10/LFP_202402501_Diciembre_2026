# Error propio cuando el archivo no tiene la cantidad de columnas esperada
class ErrorFormatoArchivo(Exception):
    pass


# Error propio cuando falta un dato o un número está mal escrito
class ErrorDatosFaltantes(Exception):
    pass


# Error propio cuando el dato está completo pero su valor no tiene sentido (ej. nota de 150)
class ErrorDatoInvalido(Exception):
    pass