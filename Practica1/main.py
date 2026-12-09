from sistema_academico import SistemaAcademico
from analizador import AnalizadorAcademico
from generador_html import GeneradorHTML
from excepciones import ErrorFormatoArchivo, ErrorDatosFaltantes


def main():
    print("Sistema de analisis academico - LFP")

    # Crea el sistema y el generador de HTML
    sistema = SistemaAcademico()
    generador = GeneradorHTML("Reportes")
    opcion = 0

    # Mantiene el menú abierto hasta elegir 6
    while opcion != 6:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Cargar archivos (estudiantes, cursos y notas)")
        print("2. Generar Reporte: Estadisticas por Cursos")
        print("3. Generar Reporte: Rendimiento por Estudiantes")
        print("4. Generar Reporte: Top 10 cursos con mayor cantidad de estudiantes")
        print("5. Generar Reporte: Cursos con Mayor Reprobacion")
        print("6. Salir")

        entrada_op = input("Seleccione una de las opciones: ").strip()
        try:
            opcion = int(entrada_op)
        except ValueError:
            print("Opcion incorrecta: ingrese un numero.")
            continue

        # Prepara el analizador con los datos cargados
        analizador = AnalizadorAcademico(
            sistema.estudiantes,
            sistema.cursos,
            sistema.notas
        )

        match opcion:
            case 1:
                print("-----------CARGA DE ARCHIVOS-----------")
                try:
                    ruta_est = input("Ingrese ruta del archivo de estudiantes: ")
                    sistema.cargar_estudiantes(ruta_est)

                    ruta_cur = input("Ingrese ruta del archivo de cursos: ")
                    sistema.cargar_cursos(ruta_cur)

                    ruta_not = input("Ingrese ruta del archivo de notas: ")
                    sistema.cargar_notas(ruta_not)

                    print("ARCHIVOS CARGADOS EXITOSAMENTE!!")
                    print(
                        f"Registros cargados -> "
                        f"Estudiantes: {len(sistema.estudiantes)} | "
                        f"Cursos: {len(sistema.cursos)} | "
                        f"Notas: {len(sistema.notas)}"
                    )
                except FileNotFoundError as e:
                    print(f"[Error] Archivo no encontrado: {e.filename}")
                except ErrorFormatoArchivo as e:
                    print(f"[Error de formato] {e}")
                except ErrorDatosFaltantes as e:
                    print(f"[Error de datos] {e}")

            case 2:
                print("---------ESTADISTICA DE CURSOS---------")
                datos = analizador.obtener_estadisticas_cursos()
                ruta_html = generador.generar_reporte_estadisticas_cursos(datos)
                print(f"Reporte guardado en: {ruta_html}")

            case 3:
                print("-------RENDIMIENTOS DE ESTUDIANTES-----")
                datos = analizador.obtener_rendimiento_estudiantes()
                ruta_html = generador.generar_reporte_rendimiento_estudiantes(datos)
                print(f"Reporte guardado en: {ruta_html}")

            case 4:
                print("TOP 10 DE CURSOS CON MAYOR CANTIDAD DE ESTUDIANTES")
                datos = analizador.obtener_top_10_cursos()
                ruta_html = generador.generar_reporte_top_10_cursos(datos)
                print(f"Reporte guardado en: {ruta_html}")

            case 5:
                print("------CURSO CON MAYOR REPROBACION------")
                datos = analizador.obtener_mayor_reprobacion()
                ruta_html = generador.generar_reporte_mayor_reprobacion(datos)
                print(f"Reporte guardado en: {ruta_html}")

            case 6:
                print("Gracias por usar el programa, saliendo...")

            case _:
                print("Opcion incorrecta")


if __name__ == "__main__":
    main()