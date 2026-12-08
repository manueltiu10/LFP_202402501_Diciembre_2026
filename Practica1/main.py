# Importamos la clase SistemaAcademico desde nuestro archivo sistema_academico.py
from sistema_academico import SistemaAcademico
#importamos la clase analizadorAcademico
from analizador import AnalizadorAcademico

def main():
    print("Sistema de analisis academico - LFP")

    # Instanciamos (creamos) el objeto de nuestra clase llamando a su constructor __init__
    sistema = SistemaAcademico()

    # Variable de control para el ciclo del menú
    opcion = 0

    # Mientras no elija 6 (salir), el menú se sigue mostrando
    while opcion != 6:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Cargar archivos (estudiantes, cursos y notas)")
        print("2. Generar Reporte: Estadisticas por Cursos")
        print("3. Generar Reporte: Rendimiento por Estudiantes")
        print("4. Generar Reporte: Top 10 cursos con mayor cantidad de estudiantes")
        print("5. Generar Reporte: Cursos con Mayor Reprobacion")
        print("6. Salir")

        # Pedimos opción al usuario
        opcion = int(input("Seleccione una de las opciones: "))

# Creamos el analizador con los datos actuales de 'sistema'
        analizador = AnalizadorAcademico(
            sistema.estudiantes,
            sistema.cursos,
            sistema.notas
        )

        # Estructura match (switch) para elegir qué bloque ejecutar
        match opcion:
            case 1:
                print("-----------CARGA DE ARCHIVOS-----------")

                # Pedimos primero la ruta de estudiantes y llamamos al método del objeto
                ruta_estudiantes = (input("Ingrese ruta del archivo de estudiantes: ")
                .strip()
                .lstrip("&")          # quita '&' si está al inicio
                .strip()             # quita espacios que quedaron tras quitar '&'
                .strip("'")          # quita comillas simples al inicio y final
                .strip('"')          # quita comillas dobles al inicio y final
                )
                sistema.cargar_estudiantes(ruta_estudiantes)

                # Luego pedimos la ruta de cursos y llamamos al siguiente método
                ruta_cursos = input("Ingrese ruta del archivo de cursos: ").strip()
                sistema.cargar_cursos(ruta_cursos)

                # Luego pedimos la ruta de notas y llamamos al tercer método
                ruta_notas= input("Ingrese ruta del archivo de notas: ").strip()
                sistema.cargar_notas(ruta_notas)

                # Mensaje final cuando terminan los tres pasos de carga
                print("ARCHIVOS CARGADOS EXITOSAMENTE!!")
                # 'len()' cuenta cuántos elementos tiene cada lista dentro del objeto 'sistema'
                # La 'f' antes de las comillas permite insertar variables o funciones entre llaves {}
                print(
                    f"Registros cargados -> "
                    f"Estudiantes: {len(sistema.estudiantes)} | "
                    f"Cursos: {len(sistema.cursos)} | "
                    f"Notas: {len(sistema.notas)}"
                    )

            case 2:
                # Por mientras lo dejamos marcado para el Nivel 2 / Nivel 3
                print("---------ESTADISTICA DE CURSOS---------")
                datos=analizador.obtener_estadisticas_cursos()
                #????????????????????
                for fila in datos:
                 print(fila)

            case 3:
                print("-------RENDIMIENTOS DE ESTUDIANTES-----")
                datos = analizador.obtener_rendimiento_estudiantes()
                for fila in datos:
                    print(fila)

            case 4:
                print("TOP 10 DE CURSOS CON MAYOR CANTIDAD DE ESTUDIANTES")
                datos = analizador.obtener_top_10_cursos()
                for fila in datos:
                    print(fila)

            case 5:
                print("------CURSO CON MAYOR REPROBACION------")
                datos = analizador.obtener_mayor_reprobacion()
                for fila in datos:
                    print(fila)

            case 6:
                print("Gracias por usar el programa, saliendo...")

            case _:
                # Si escribe un número que no está en los case anteriores
                print("Opcion incorrecta")


# Punto de entrada: ejecuta main() cuando corremos main.py
if __name__ == "__main__":
    main()