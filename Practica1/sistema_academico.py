class SistemaAcademico:
    def __init__(self):
        # Atributos donde se guardarán las listas de diccionarios
        self.estudiantes = []
        self.cursos = []
        self.notas = []

    # Método para leer estudiantes, formato: carnet, nombre, apellido, semestre
    def cargar_estudiantes(self, ruta):
        # Limpiamos la lista por si el usuario carga archivos más de una vez
        self.estudiantes = []

        # 'with open' abre el archivo en modo lectura ("r") y lo cierra al salir del bloque
        with open(ruta, "r", encoding="utf-8") as archivo:
            # Recorremos cada línea del archivo de texto
            for linea in archivo:
                # '.strip()' borra espacios y saltos de línea (\n) al inicio y al final
                limpia = linea.strip()

                # Si la línea está vacía, 'continue' salta a la siguiente línea
                if limpia == "":
                    continue

                # '.split(",")' separa el texto por comas y devuelve una lista de strings
                campos = limpia.split(",")

                # Armamos un diccionario con cada campo en su tipo de dato correspondiente
                estudiante = {
                    "carnet": campos[0].strip(),
                    "nombre": campos[1].strip(),
                    "apellido": campos[2].strip(),
                    "semestre": int(campos[3].strip())
                }

                # Guardamos el diccionario dentro de self.estudiantes
                self.estudiantes.append(estudiante)

    # Método para leer cursos.lfp -> formato: codigo, nombre, creditos, semestre
    def cargar_cursos(self, ruta):
        self.cursos = []

        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                limpia = linea.strip()
                if limpia == "":
                    continue

                campos = limpia.split(",")

                curso = {
                    "codigo": campos[0].strip(),
                    "nombre": campos[1].strip(),
                    "creditos": int(campos[2].strip()),
                    "semestre": int(campos[3].strip())
                }

                self.cursos.append(curso)

    # Método para leer notas.lfp -> formato: codigo_curso, carnet, nota, ciclo, anio
    def cargar_notas(self, ruta):
        self.notas = []

        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                limpia = linea.strip()
                if limpia == "":
                    continue

                campos = limpia.split(",")

                nota_obj = {
                    "codigo_curso": campos[0].strip(),
                    "carnet": campos[1].strip(),
                    # 'float()' convierte el texto de la nota a decimal (ej. 75.5)
                    "nota": float(campos[2].strip()),
                    "ciclo": campos[3].strip(),
                    "anio": int(campos[4].strip())
                }

                self.notas.append(nota_obj)