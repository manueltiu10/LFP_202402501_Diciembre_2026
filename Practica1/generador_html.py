import os


class GeneradorHTML:
    # Crea la carpeta "Reportes" junto a los .py (así no depende de dónde se ejecute)
    def __init__(self, carpeta_salida="Reportes"):
        base = os.path.dirname(os.path.abspath(__file__))
        self.carpeta_salida = os.path.join(base, carpeta_salida)
        os.makedirs(self.carpeta_salida, exist_ok=True)

    # Cambia los caracteres especiales para que no rompan el HTML
    def _escapar(self, valor):
        texto = str(valor)
        texto = texto.replace("&", "&amp;")  # el & va primero
        texto = texto.replace("<", "&lt;")
        texto = texto.replace(">", "&gt;")
        texto = texto.replace('"', "&quot;")
        return texto

    # Arma una fila <tr> con una celda <td> por cada valor
    def _construir_fila(self, valores):
        celdas = ""
        for valor in valores:
            celdas += f"<td>{self._escapar(valor)}</td>"
        return f"<tr>{celdas}</tr>\n"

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
            filas += self._construir_fila([
                item["codigo"], item["nombre"], item["cantidad_estudiantes"],
                item["promedio"], item["maxima"], item["minima"],
                item["desviacion_estandar"], item["mediana"]
            ])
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
            filas += self._construir_fila([
                item["nombre_completo"], item["carnet"], item["promedio"],
                item["aprobados"], item["reprobados"], item["creditos_acumulados"]
            ])
        html = self._construir_documento_html(
            "Reporte 2: Rendimiento por Estudiante", encabezados, filas
        )
        return self._guardar_archivo("reporte_rendimiento_estudiantes.html", html)

    def generar_reporte_top_10_cursos(self, datos):
        encabezados = ["Posición", "Código", "Curso", "Estudiantes Registrados"]
        filas = ""
        for item in datos:
            filas += self._construir_fila([
                item["posicion"], item["codigo"], item["nombre"], item["cantidad_estudiantes"]
            ])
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
            filas += self._construir_fila([
                item["codigo"], item["nombre"], item["total_estudiantes"],
                item["aprobados"], item["reprobados"], f"{item['porcentaje_reprobacion']}%"
            ])
        html = self._construir_documento_html(
            "Reporte 4: Cursos con Mayor Índice de Reprobación", encabezados, filas
        )
        return self._guardar_archivo("reporte_mayor_reprobacion.html", html)