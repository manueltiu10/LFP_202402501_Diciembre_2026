# Error propio cuando el archivo no tiene la cantidad de columnas esperada
class ErrorFormatoArchivo(Exception):
    pass


# Error propio cuando falta un dato o un número está mal escrito
class ErrorDatosFaltantes(Exception):
    pass