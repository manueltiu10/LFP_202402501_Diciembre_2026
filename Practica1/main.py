from sistema_academico import SistemaAcademico
from analizador import AnalizadorAcademico
from generador_html import GeneradorHTML
from excepciones import ErrorFormatoArchivo, ErrorDatosFaltantes, ErrorDatoInvalido


# Muestra las opciones del menú principal
def mostrar_menu():
    print("\n--- MENU PRINCIPAL ---")
    print("1. Cargar archivo de estudiantes")
    print("2. Cargar archivo de cursos")
    print("3. Cargar archivo de notas")
    print("4. Generar Reporte: Estadisticas por Curso")
    print("5. Generar Reporte: Rendimiento por Estudiante")
    print("6. Generar Reporte: Top 10 cursos con mayor cantidad de estudiantes")
    print("7. Generar Reporte: Cursos con Mayor Reprobacion")
    print("8. Salir")


# Pide la ruta, carga el archivo con el método recibido y muestra el resultado o el error
def cargar_archivo(metodo_carga, nombre):
    try:
        ruta = input(f"Ingrese ruta del archivo de {nombre}: ")
        cantidad = metodo_carga(ruta)
        print(f"Archivo de {nombre} cargado: {cantidad} registros.")
        if cantidad == 0:
            print("Aviso: el archivo no tiene registros.")
    except FileNotFoundError as e:
        print(f"[Error] Archivo no encontrado: {e.filename}")
    except ErrorFormatoArchivo as e:
        print(f"[Error de formato] {e}")
    except (ErrorDatosFaltantes, ErrorDatoInvalido) as e:
        print(f"[Error de datos] {e}")
    except UnicodeDecodeError:
        print("[Error] El archivo no está guardado en UTF-8.")
    except OSError as e:
        print(f"[Error] No se pudo leer el archivo: {e}")


# Revisa que estén los 3 archivos cargados; si sí, devuelve el analizador listo
def preparar_analisis(sistema):
    if not sistema.datos_completos():
        print("Primero cargue los 3 archivos (opciones 1, 2 y 3).")
        return None

    # Muestra hasta 5 avisos de notas sin estudiante o sin curso
    avisos = sistema.obtener_advertencias()
    for aviso in avisos[:5]:
        print(aviso)
    if len(avisos) > 5:
        print(f"... y {len(avisos) - 5} avisos más.")

    return AnalizadorAcademico(sistema.estudiantes, sistema.cursos, sistema.notas)


def main():
    print("Sistema de analisis academico - LFP")

    # Crea el sistema y el generador de HTML
    sistema = SistemaAcademico()
    generador = GeneradorHTML("Reportes")
    opcion = 0

    # Mantiene el menú abierto hasta elegir 8
    while opcion != 8:
        mostrar_menu()

        entrada_op = input("Seleccione una de las opciones: ").strip()
        try:
            opcion = int(entrada_op)
        except ValueError:
            print("Opcion incorrecta: ingrese un numero.")
            continue

        match opcion:
            case 1:
                print("-----------CARGA DE ESTUDIANTES-----------")
                cargar_archivo(sistema.cargar_estudiantes, "estudiantes")

            case 2:
                print("-------------CARGA DE CURSOS--------------")
                cargar_archivo(sistema.cargar_cursos, "cursos")

            case 3:
                print("-------------CARGA DE NOTAS---------------")
                cargar_archivo(sistema.cargar_notas, "notas")

            case 4:
                analizador = preparar_analisis(sistema)
                if analizador:
                    print("---------ESTADISTICA DE CURSOS---------")
                    datos = analizador.obtener_estadisticas_cursos()
                    ruta_html = generador.generar_reporte_estadisticas_cursos(datos)
                    print(f"Reporte guardado en: {ruta_html}")

            case 5:
                analizador = preparar_analisis(sistema)
                if analizador:
                    print("-------RENDIMIENTOS DE ESTUDIANTES-----")
                    datos = analizador.obtener_rendimiento_estudiantes()
                    ruta_html = generador.generar_reporte_rendimiento_estudiantes(datos)
                    print(f"Reporte guardado en: {ruta_html}")

            case 6:
                analizador = preparar_analisis(sistema)
                if analizador:
                    print("TOP 10 DE CURSOS CON MAYOR CANTIDAD DE ESTUDIANTES")
                    datos = analizador.obtener_top_10_cursos()
                    ruta_html = generador.generar_reporte_top_10_cursos(datos)
                    print(f"Reporte guardado en: {ruta_html}")

            case 7:
                analizador = preparar_analisis(sistema)
                if analizador:
                    print("------CURSOS CON MAYOR REPROBACION-----")
                    datos = analizador.obtener_mayor_reprobacion()
                    ruta_html = generador.generar_reporte_mayor_reprobacion(datos)
                    print(f"Reporte guardado en: {ruta_html}")

            case 8:
                print("Gracias por usar el programa, saliendo...")

            case _:
                print("Opcion incorrecta")


if __name__ == "__main__":
    main()