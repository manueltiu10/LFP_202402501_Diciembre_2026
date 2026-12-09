from excepciones import ErrorFormatoArchivo, ErrorDatosFaltantes


class SistemaAcademico:
    # Guarda las listas vacías cuando creamos el objeto
    def __init__(self):
        self.estudiantes = []
        self.cursos = []
        self.notas = []

    # Quita espacios, '&' y comillas si copiamos la ruta en Windows
    def _limpiar_ruta(self, ruta):
        return ruta.strip().lstrip("&").strip().strip("'").strip('"')

    # Lee estudiantes.lfp -> carnet, nombre, apellido, semestre
    def cargar_estudiantes(self, ruta):
        ruta_limpia = self._limpiar_ruta(ruta)
        lista_temporal = []
        num_linea = 0

        # Abre el archivo para leer texto
        with open(ruta_limpia, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                num_linea += 1
                limpia = linea.strip()
                # Salta líneas vacías
                if limpia == "":
                    continue

                # Separa el texto por comas
                partes = limpia.split(",")
                if len(partes) != 4:
                    raise ErrorFormatoArchivo(f"Estudiantes línea {num_linea}: faltan o sobran columnas.")

                carnet = partes[0].strip()
                nombre = partes[1].strip()
                apellido = partes[2].strip()
                semestre_txt = partes[3].strip()

                # Revisa que ningún campo quede vacío
                if not carnet or not nombre or not apellido or not semestre_txt:
                    raise ErrorDatosFaltantes(f"Estudiantes línea {num_linea}: hay campos vacíos.")

                # Convierte semestre a número entero
                try:
                    semestre = int(semestre_txt)
                except ValueError:
                    raise ErrorDatosFaltantes(f"Estudiantes línea {num_linea}: semestre inválido.")

                lista_temporal.append({
                    "carnet": carnet,
                    "nombre": nombre,
                    "apellido": apellido,
                    "semestre": semestre
                })

        # Guarda todo solo si no hubo errores en ninguna línea
        self.estudiantes = lista_temporal

    # Lee cursos.lfp -> codigo, nombre, creditos, semestre
    def cargar_cursos(self, ruta):
        ruta_limpia = self._limpiar_ruta(ruta)
        lista_temporal = []
        num_linea = 0

        with open(ruta_limpia, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                num_linea += 1
                limpia = linea.strip()
                if limpia == "":
                    continue

                partes = limpia.split(",")
                if len(partes) != 4:
                    raise ErrorFormatoArchivo(f"Cursos línea {num_linea}: faltan o sobran columnas.")

                codigo = partes[0].strip()
                nombre = partes[1].strip()
                creditos_txt = partes[2].strip()
                semestre_txt = partes[3].strip()

                if not codigo or not nombre or not creditos_txt or not semestre_txt:
                    raise ErrorDatosFaltantes(f"Cursos línea {num_linea}: hay campos vacíos.")

                try:
                    creditos = int(creditos_txt)
                    semestre = int(semestre_txt)
                except ValueError:
                    raise ErrorDatosFaltantes(f"Cursos línea {num_linea}: créditos o semestre inválidos.")

                lista_temporal.append({
                    "codigo": codigo,
                    "nombre": nombre,
                    "creditos": creditos,
                    "semestre": semestre
                })

        self.cursos = lista_temporal

    # Lee notas.lfp -> codigo_curso, carnet, nota, ciclo, anio
    def cargar_notas(self, ruta):
        ruta_limpia = self._limpiar_ruta(ruta)
        lista_temporal = []
        num_linea = 0

        with open(ruta_limpia, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                num_linea += 1
                limpia = linea.strip()
                if limpia == "":
                    continue

                partes = limpia.split(",")
                if len(partes) != 5:
                    raise ErrorFormatoArchivo(f"Notas línea {num_linea}: faltan o sobran columnas.")

                codigo_curso = partes[0].strip()
                carnet = partes[1].strip()
                nota_txt = partes[2].strip()
                ciclo = partes[3].strip()
                anio_txt = partes[4].strip()

                if not codigo_curso or not carnet or not nota_txt or not ciclo or not anio_txt:
                    raise ErrorDatosFaltantes(f"Notas línea {num_linea}: hay campos vacíos.")

                try:
                    # float permite notas con decimales (ej. 66.5)
                    nota = float(nota_txt)
                    anio = int(anio_txt)
                except ValueError:
                    raise ErrorDatosFaltantes(f"Notas línea {num_linea}: nota o año inválidos.")

                lista_temporal.append({
                    "codigo_curso": codigo_curso,
                    "carnet": carnet,
                    "nota": nota,
                    "ciclo": ciclo,
                    "anio": anio
                })

        self.notas = lista_temporal