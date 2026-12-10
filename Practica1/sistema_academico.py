from excepciones import ErrorFormatoArchivo, ErrorDatosFaltantes, ErrorDatoInvalido


class SistemaAcademico:
    # Guarda las listas vacías cuando creamos el objeto
    def __init__(self):
        self.estudiantes = []
        self.cursos = []
        self.notas = []

    # Quita espacios, '&' y comillas si copiamos la ruta en Windows
    def _limpiar_ruta(self, ruta):
        return ruta.strip().lstrip("&").strip().strip("'").strip('"')

    # Lee el archivo y devuelve una lista de (número de línea, campos)
    # Valida columnas y campos vacíos; salta líneas vacías y el encabezado si lo trae
    def _leer_registros(self, ruta, nombre, columnas, primer_campo):
        ruta_limpia = self._limpiar_ruta(ruta)
        registros = []
        num_linea = 0

        # utf-8-sig ignora el BOM que Windows a veces agrega al inicio
        with open(ruta_limpia, "r", encoding="utf-8-sig") as archivo:
            for linea in archivo:
                num_linea += 1
                limpia = linea.strip()
                # Salta líneas vacías
                if limpia == "":
                    continue

                # Separa el texto por comas y limpia los espacios de cada campo
                partes = limpia.split(",")
                for i in range(len(partes)):
                    partes[i] = partes[i].strip()

                # Salta el encabezado (ej. "carnet,nombre,...") solo antes del primer registro
                if len(registros) == 0 and partes[0].lower() == primer_campo:
                    continue

                if len(partes) != columnas:
                    raise ErrorFormatoArchivo(f"{nombre} línea {num_linea}: faltan o sobran columnas.")

                # Revisa que ningún campo quede vacío
                for campo in partes:
                    if campo == "":
                        raise ErrorDatosFaltantes(f"{nombre} línea {num_linea}: hay campos vacíos.")

                registros.append((num_linea, partes))

        return registros

    # Convierte texto a entero; si no se puede lanza el error propio
    def _a_entero(self, texto, nombre, num_linea, campo):
        try:
            return int(texto)
        except ValueError:
            raise ErrorDatosFaltantes(f"{nombre} línea {num_linea}: {campo} inválido.")

    # Convierte texto a decimal (permite notas como 66.5)
    def _a_decimal(self, texto, nombre, num_linea, campo):
        try:
            return float(texto)
        except ValueError:
            raise ErrorDatosFaltantes(f"{nombre} línea {num_linea}: {campo} inválido.")

    # Lee estudiantes.lfp -> carnet, nombre, apellido, semestre
    def cargar_estudiantes(self, ruta):
        registros = self._leer_registros(ruta, "Estudiantes", 4, "carnet")
        lista_temporal = []

        for num_linea, p in registros:
            semestre = self._a_entero(p[3], "Estudiantes", num_linea, "semestre")
            if semestre < 0:
                raise ErrorDatoInvalido(f"Estudiantes línea {num_linea}: semestre negativo.")

            lista_temporal.append({
                "carnet": p[0],
                "nombre": p[1],
                "apellido": p[2],
                "semestre": semestre
            })

        # Guarda todo solo si no hubo errores en ninguna línea
        self.estudiantes = lista_temporal
        return len(lista_temporal)

    # Lee cursos.lfp -> codigo, nombre, creditos, semestre
    def cargar_cursos(self, ruta):
        registros = self._leer_registros(ruta, "Cursos", 4, "codigo")
        lista_temporal = []

        for num_linea, p in registros:
            creditos = self._a_entero(p[2], "Cursos", num_linea, "créditos")
            semestre = self._a_entero(p[3], "Cursos", num_linea, "semestre")
            if creditos < 0 or semestre < 0:
                raise ErrorDatoInvalido(f"Cursos línea {num_linea}: créditos o semestre negativos.")

            lista_temporal.append({
                "codigo": p[0],
                "nombre": p[1],
                "creditos": creditos,
                "semestre": semestre
            })

        self.cursos = lista_temporal
        return len(lista_temporal)

    # Lee notas.lfp -> codigo_curso, carnet, nota, ciclo, anio
    def cargar_notas(self, ruta):
        registros = self._leer_registros(ruta, "Notas", 5, "codigo_curso")
        lista_temporal = []

        for num_linea, p in registros:
            nota = self._a_decimal(p[2], "Notas", num_linea, "nota")
            anio = self._a_entero(p[4], "Notas", num_linea, "año")

            # La nota debe estar entre 0 y 100 (esta forma también rechaza "nan")
            if not (0 <= nota <= 100):
                raise ErrorDatoInvalido(f"Notas línea {num_linea}: la nota debe estar entre 0 y 100.")

            lista_temporal.append({
                "codigo_curso": p[0],
                "carnet": p[1],
                "nota": nota,
                "ciclo": p[3],
                "anio": anio
            })

        self.notas = lista_temporal
        return len(lista_temporal)

    # Dice si ya se cargaron los 3 archivos (para no generar reportes vacíos)
    def datos_completos(self):
        return len(self.estudiantes) > 0 and len(self.cursos) > 0 and len(self.notas) > 0

    # Revisa que cada nota apunte a un estudiante y a un curso que existan
    # Devuelve una lista de avisos (no detiene el programa)
    def obtener_advertencias(self):
        avisos = []

        # Diccionarios usados solo para buscar rápido si existe el dato
        carnets = {}
        for est in self.estudiantes:
            carnets[est["carnet"]] = True
        codigos = {}
        for cur in self.cursos:
            codigos[cur["codigo"]] = True

        for reg in self.notas:
            if reg["carnet"] not in carnets:
                avisos.append(f"Aviso: hay una nota del carnet {reg['carnet']} que no está en estudiantes.")
            if reg["codigo_curso"] not in codigos:
                avisos.append(f"Aviso: hay una nota del curso {reg['codigo_curso']} que no está en cursos.")

        return avisos