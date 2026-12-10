import math

NOTA_APROBACION = 61   # nota mínima para aprobar (si cambia, se cambia solo aquí)
TOP_N = 10             # cuántos cursos salen en el Top


class AnalizadorAcademico:
    # Guarda los datos cargados para hacer los cálculos
    def __init__(self, estudiantes, cursos, notas):
        self.estudiantes = estudiantes
        self.cursos = cursos
        self.notas = notas

    # Suma todo y divide entre cuántos datos hay
    def _calcular_promedio(self, valores):
        if len(valores) == 0:
            return 0.0
        return sum(valores) / len(valores)

    # Ordena los valores y busca el número del centro
    def _calcular_mediana(self, valores):
        n = len(valores)
        if n == 0:
            return 0.0

        ordenados = sorted(valores)
        mitad = n // 2  # División entera

        if n % 2 != 0:
            return ordenados[mitad]
        return (ordenados[mitad - 1] + ordenados[mitad]) / 2.0

    # Mide qué tan separadas están las notas respecto al promedio (poblacional: divide entre n)
    def _calcular_desviacion_estandar(self, valores):
        n = len(valores)
        if n <= 1:
            return 0.0

        promedio = self._calcular_promedio(valores)
        suma_cuadrados = 0.0
        for nota in valores:
            diferencia = nota - promedio
            suma_cuadrados += diferencia * diferencia

        return math.sqrt(suma_cuadrados / n)

    # Cuenta los estudiantes distintos con nota en un curso (cada carnet una sola vez)
    def _contar_estudiantes_unicos(self, codigo_curso):
        carnets_unicos = []

        for reg in self.notas:
            if reg["codigo_curso"] == codigo_curso:
                if reg["carnet"] not in carnets_unicos:
                    carnets_unicos.append(reg["carnet"])

        return len(carnets_unicos)

    # Reporte 1: estadísticas por cada curso
    def obtener_estadisticas_cursos(self):
        resultados = []

        for curso in self.cursos:
            codigo_curso = curso["codigo"]
            notas_curso = []

            # Junta las notas que pertenecen a este curso
            for reg in self.notas:
                if reg["codigo_curso"] == codigo_curso:
                    notas_curso.append(reg["nota"])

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
                # Estudiantes distintos; las estadísticas usan todas las notas
                "cantidad_estudiantes": self._contar_estudiantes_unicos(codigo_curso),
                "promedio": round(promedio, 2),
                "maxima": nota_max,
                "minima": nota_min,
                "desviacion_estandar": round(desv_std, 2),
                "mediana": round(mediana, 2)
            })

        return resultados

    # Reporte 2: promedio, aprobados, reprobados y créditos por estudiante
    def obtener_rendimiento_estudiantes(self):
        resultados = []

        # Relaciona código de curso -> créditos para sumar rápido
        creditos_por_curso = {}
        for curso in self.cursos:
            creditos_por_curso[curso["codigo"]] = curso["creditos"]

        for est in self.estudiantes:
            carnet = est["carnet"]
            notas_est = []
            aprobados = 0
            reprobados = 0
            creditos_acumulados = 0
            cursos_aprobados = []  # para no sumar dos veces los créditos del mismo curso

            for reg in self.notas:
                if reg["carnet"] == carnet:
                    calificacion = reg["nota"]
                    notas_est.append(calificacion)

                    # Aprueba con NOTA_APROBACION o más; reprueba con menos
                    if calificacion >= NOTA_APROBACION:
                        aprobados += 1
                        cod_cur = reg["codigo_curso"]
                        if cod_cur in creditos_por_curso and cod_cur not in cursos_aprobados:
                            creditos_acumulados += creditos_por_curso[cod_cur]
                            cursos_aprobados.append(cod_cur)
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

    # Reporte 3: top de cursos contando cada estudiante una sola vez
    def obtener_top_10_cursos(self):
        lista_cursos = []

        for curso in self.cursos:
            cantidad = self._contar_estudiantes_unicos(curso["codigo"])

            # Solo entran cursos con al menos un estudiante
            if cantidad > 0:
                lista_cursos.append({
                    "codigo": curso["codigo"],
                    "nombre": curso["nombre"],
                    "cantidad_estudiantes": cantidad
                })

        # Ordena de mayor a menor según cantidad_estudiantes y corta en TOP_N
        lista_cursos.sort(key=lambda item: item["cantidad_estudiantes"], reverse=True)
        top = lista_cursos[:TOP_N]

        resultado_con_posicion = []
        posicion = 1
        for item in top:
            resultado_con_posicion.append({
                "posicion": posicion,
                "codigo": item["codigo"],
                "nombre": item["nombre"],
                "cantidad_estudiantes": item["cantidad_estudiantes"]
            })
            posicion += 1

        return resultado_con_posicion

    # Reporte 4: cursos ordenados de mayor a menor porcentaje de reprobación
    # (el total cuenta registros de nota, así aprobados + reprobados = total)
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
                    if reg["nota"] >= NOTA_APROBACION:
                        aprobados += 1
                    else:
                        reprobados += 1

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

        resultados.sort(key=lambda item: item["porcentaje_reprobacion"], reverse=True)
        return resultados