import os


class GeneradorHTML:
    # Crea la carpeta "Reportes" si todavía no existe
    def __init__(self, carpeta_salida="Reportes"):
        self.carpeta_salida = carpeta_salida
        os.makedirs(self.carpeta_salida, exist_ok=True)

    # Arma la estructura básica de la página HTML con su tabla
    def _construir_documento_html(self, titulo, encabezados, filas_html):
        ths = ""
        for col in encabezados:
            ths += f"<th>{col}</th>"

        return f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{titulo}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 24px; background-color: #f7f9fc; color: #222; }}
        h1 {{ color: #1b365d; }}
        table {{ width: 100%; border-collapse: collapse; background: #fff; margin-top: 16px; }}
        th, td {{ border: 1px solid #cbd5e1; padding: 10px; text-align: left; }}
        th {{ background-color: #1b365d; color: #fff; }}
        tr:nth-child(even) {{ background-color: #f1f5f9; }}
    </style>
</head>
<body>
    <h1>{titulo}</h1>
    <table>
        <thead>
            <tr>{ths}</tr>
        </thead>
        <tbody>
            {filas_html}
        </tbody>
    </table>
</body>
</html>
"""

    # Guarda el texto HTML dentro de la carpeta Reportes
    def _guardar_archivo(self, nombre_archivo, contenido_html):
        ruta_completa = os.path.join(self.carpeta_salida, nombre_archivo)
        with open(ruta_completa, "w", encoding="utf-8") as archivo:
            archivo.write(contenido_html)
        return ruta_completa

    def generar_reporte_estadisticas_cursos(self, datos):
        encabezados = [
            "Código", "Curso", "Estudiantes", "Promedio",
            "Nota Máxima", "Nota Mínima", "Desviación Estándar", "Mediana"
        ]
        filas = ""
        for item in datos:
            filas += (
                f"<tr>"
                f"<td>{item['codigo']}</td>"
                f"<td>{item['nombre']}</td>"
                f"<td>{item['cantidad_estudiantes']}</td>"
                f"<td>{item['promedio']}</td>"
                f"<td>{item['maxima']}</td>"
                f"<td>{item['minima']}</td>"
                f"<td>{item['desviacion_estandar']}</td>"
                f"<td>{item['mediana']}</td>"
                f"</tr>"
            )
        html = self._construir_documento_html(
            "Reporte 1: Estadísticas Generales por Curso", encabezados, filas
        )
        return self._guardar_archivo("reporte_estadisticas_cursos.html", html)

    def generar_reporte_rendimiento_estudiantes(self, datos):
        encabezados = [
            "Nombre Completo", "Carnet", "Promedio General",
            "Cursos Aprobados", "Cursos Reprobados", "Créditos Acumulados"
        ]
        filas = ""
        for item in datos:
            filas += (
                f"<tr>"
                f"<td>{item['nombre_completo']}</td>"
                f"<td>{item['carnet']}</td>"
                f"<td>{item['promedio']}</td>"
                f"<td>{item['aprobados']}</td>"
                f"<td>{item['reprobados']}</td>"
                f"<td>{item['creditos_acumulados']}</td>"
                f"</tr>"
            )
        html = self._construir_documento_html(
            "Reporte 2: Rendimiento por Estudiante", encabezados, filas
        )
        return self._guardar_archivo("reporte_rendimiento_estudiantes.html", html)

    def generar_reporte_top_10_cursos(self, datos):
        encabezados = ["Posición", "Código", "Curso", "Estudiantes Registrados"]
        filas = ""
        for item in datos:
            filas += (
                f"<tr>"
                f"<td>{item['posicion']}</td>"
                f"<td>{item['codigo']}</td>"
                f"<td>{item['nombre']}</td>"
                f"<td>{item['cantidad_estudiantes']}</td>"
                f"</tr>"
            )
        html = self._construir_documento_html(
            "Reporte 3: Top 10 Cursos con Mayor Cantidad de Estudiantes", encabezados, filas
        )
        return self._guardar_archivo("reporte_top_10_cursos.html", html)

    def generar_reporte_mayor_reprobacion(self, datos):
        encabezados = [
            "Código", "Curso", "Total Estudiantes",
            "Aprobados", "Reprobados", "% Reprobación"
        ]
        filas = ""
        for item in datos:
            filas += (
                f"<tr>"
                f"<td>{item['codigo']}</td>"
                f"<td>{item['nombre']}</td>"
                f"<td>{item['total_estudiantes']}</td>"
                f"<td>{item['aprobados']}</td>"
                f"<td>{item['reprobados']}</td>"
                f"<td>{item['porcentaje_reprobacion']}%</td>"
                f"</tr>"
            )
        html = self._construir_documento_html(
            "Reporte 4: Cursos con Mayor Índice de Reprobación", encabezados, filas
        )
        return self._guardar_archivo("reporte_mayor_reprobacion.html", html)