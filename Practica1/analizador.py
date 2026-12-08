# Importamos 'math' (librería estándar de Python) únicamente para math.sqrt() (raíz cuadrada)
import math


class AnalizadorAcademico:
    # Constructor: recibe las listas ya cargadas desde SistemaAcademico
    def __init__(self, estudiantes, cursos, notas):
        self.estudiantes = estudiantes
        self.cursos = cursos
        self.notas = notas

    # --- MÉTODOS AUXILIARES DE CÁLCULO (uso interno de la clase) ---

    def _calcular_promedio(self, valores):
        # Si no hay notas (lista vacía), devolvemos 0.0 para evitar división entre cero
        if len(valores) == 0:
            return 0.0
        # 'sum(valores)' suma todos los números y '/' divide entre la cantidad de elementos
        return sum(valores) / len(valores)

    def _calcular_mediana(self, valores):
        n = len(valores)
        if n == 0:
            return 0.0

        # 'sorted(valores)' crea una nueva lista ordenada de menor a mayor sin dañar la original
        ordenados = sorted(valores)
        mitad = n // 2  # '//' es división entera (sin decimales)

        # Si la cantidad es impar (ej. 5 elementos -> índices 0,1,2,3,4), el centro es ordenados[2]
        if n % 2 != 0:
            return ordenados[mitad]

        # Si es par (ej. 4 elementos -> índices 0,1,2,3), es el promedio de los dos centrales
        return (ordenados[mitad - 1] + ordenados[mitad]) / 2.0

    def _calcular_desviacion_estandar(self, valores):
        n = len(valores)
        # Con 0 o 1 dato, la desviación estándar es 0.0
        if n <= 1:
            return 0.0

        promedio = self._calcular_promedio(valores)
        # Sumamos (cada_nota - promedio)^2 para cada nota usando un ciclo for
        suma_cuadrados = 0.0
        for nota in valores:
            diferencia = nota - promedio
            suma_cuadrados += diferencia * diferencia

        # Desviación estándar poblacional: raiz cuadrada de (suma_cuadrados / n)
        return math.sqrt(suma_cuadrados / n)
    # --- REPORTE 1: ESTADÍSTICAS GENERALES POR CURSO ---
    def obtener_estadisticas_cursos(self):
        resultados = []

        # Recorremos cada curso registrado en self.cursos
        for curso in self.cursos:
            codigo_curso = curso["codigo"]
            notas_curso = []

            # Buscamos todas las notas que correspondan a este curso
            for registro_nota in self.notas:
                if registro_nota["codigo_curso"] == codigo_curso:
                    notas_curso.append(registro_nota["nota"])

            # Si hay notas, calculamos métricas; si no, dejamos valores en 0
            if len(notas_curso) > 0:
                nota_max = max(notas_curso)
                nota_min = min(notas_curso)
                promedio = self._calcular_promedio(notas_curso)
                mediana = self._calcular_mediana(notas_curso)
                desv_std = self._calcular_desviacion_estandar(notas_curso)
            else:
                nota_max = 0.0
                nota_min = 0.0
                promedio = 0.0
                mediana = 0.0
                desv_std = 0.0

            resultados.append({
                "codigo": codigo_curso,
                "nombre": curso["nombre"],
                "cantidad_estudiantes": len(notas_curso),
                "promedio": round(promedio, 2),
                "maxima": nota_max,
                "minima": nota_min,
                "desviacion_estandar": round(desv_std, 2),
                "mediana": round(mediana, 2)
            })

        return resultados

    # --- REPORTE 2: RENDIMIENTO POR ESTUDIANTE ---
    def obtener_rendimiento_estudiantes(self):
        resultados = []

        # Creamos un diccionario rápido para buscar créditos de un curso por su código
        creditos_por_curso = {}
        for curso in self.cursos:
            creditos_por_curso[curso["codigo"]] = curso["creditos"]

        for est in self.estudiantes:
            carnet = est["carnet"]
            notas_est = []
            aprobados = 0
            reprobados = 0
            creditos_acumulados = 0

            # Recorremos todas las notas buscando las de este carnet
            for reg in self.notas:
                if reg["carnet"] == carnet:
                    calificacion = reg["nota"]
                    notas_est.append(calificacion)

                    # Condicional que pide el enunciado: >= 61 aprueba, < 61 reprueba
                    if calificacion >= 61:
                        aprobados += 1
                        # Sumamos créditos del curso si existe en nuestro diccionario de cursos
                        cod_cur = reg["codigo_curso"]
                        if cod_cur in creditos_por_curso:
                            creditos_acumulados += creditos_por_curso[cod_cur]
                    else:
                        reprobados += 1

            promedio_general = self._calcular_promedio(notas_est)
            nombre_completo = f"{est['nombre']} {est['apellido']}"

            resultados.append({
                "nombre_completo": nombre_completo,
                "carnet": carnet,
                "promedio": round(promedio_general, 2),
                "aprobados": aprobados,
                "reprobados": reprobados,
                "creditos_acumulados": creditos_acumulados
            })

        return resultados

    # --- REPORTE 3: TOP 10 CURSOS CON MAYOR CANTIDAD DE ESTUDIANTES ---
    def obtener_top_10_cursos(self):
        lista_cursos = []

        for curso in self.cursos:
            codigo_curso = curso["codigo"]
            # Usamos una lista auxiliar para guardar carnets únicos sin repetir
            carnets_unicos = []

            for reg in self.notas:
                if reg["codigo_curso"] == codigo_curso:
                    carnet = reg["carnet"]
                    # 'not in' verifica que ese carnet aún no esté contado en este curso
                    if carnet not in carnets_unicos:
                        carnets_unicos.append(carnet)

            lista_cursos.append({
                "codigo": codigo_curso,
                "nombre": curso["nombre"],
                "cantidad_estudiantes": len(carnets_unicos)
            })

        # Ordenamos de mayor a menor cantidad usando 'key' y 'reverse=True'
        # 'lambda item: item["cantidad_estudiantes"]' indica por qué campo ordenar cada diccionario
        lista_cursos.sort(key=lambda item: item["cantidad_estudiantes"], reverse=True)

        # Cortamos los primeros 10 elementos con [:10] (si hay menos de 10, devuelve todos)
        top_10 = lista_cursos[:10]

        # Agregamos la posición (1, 2, 3...)
        resultado_con_posicion = []
        posicion = 1
        for item in top_10:
            item_con_pos = {
                "posicion": posicion,
                "codigo": item["codigo"],
                "nombre": item["nombre"],
                "cantidad_estudiantes": item["cantidad_estudiantes"]
            }
            resultado_con_posicion.append(item_con_pos)
            posicion += 1

        return resultado_con_posicion

    # --- REPORTE 4: CURSOS CON MAYOR ÍNDICE DE REPROBACIÓN ---
    def obtener_mayor_reprobacion(self):
        resultados = []

        for curso in self.cursos:
            codigo_curso = curso["codigo"]
            total_registros = 0
            aprobados = 0
            reprobados = 0

            for reg in self.notas:
                if reg["codigo_curso"] == codigo_curso:
                    total_registros += 1
                    if reg["nota"] >= 61:
                        aprobados += 1
                    else:
                        reprobados += 1

            # Evitamos división entre cero si un curso no tiene notas registradas
            if total_registros > 0:
                porcentaje_reprobacion = (reprobados / total_registros) * 100
            else:
                porcentaje_reprobacion = 0.0

            resultados.append({
                "codigo": codigo_curso,
                "nombre": curso["nombre"],
                "total_estudiantes": total_registros,
                "aprobados": aprobados,
                "reprobados": reprobados,
                "porcentaje_reprobacion": round(porcentaje_reprobacion, 2)
            })

        # Ordenamos de mayor a menor porcentaje de reprobación
        resultados.sort(key=lambda item: item["porcentaje_reprobacion"], reverse=True)
        return resultados