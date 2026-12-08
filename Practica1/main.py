print("Sistema de analisis academico - LFP")
opcion=1
while opcion !=6:
    print("1. Cargar archivo de estudiantes")
    print("2. Generar Reporte: Estadisticas por Cursos")
    print("3. Generar Reporte: Rendimiento por Estudiantes")
    print("4. Generar Reporte: Top 10 cursos con mayor cantidad de estudiantes")
    print("5. Generar Reporte: Cursos con Mayor Reprobación ")
    print("6. salir")
    print("seleccione una de las opciones: ")
    opcion=int (input())
##es como el menu en ves de switch de cs
    match opcion:
        case 1:
            print("-----------CARGA DE ARCHIVOS------------")
            ##codigo codigo y luego pedirle que cargue el archivo de cursos
            print("cargar archivo de cursos")
            ##codigo codigo codigo y luego pedirle que carge archivo de notas
            print("cargar archivo de notas")
            ##codigo codigo codigo y luego mandamos un mensaje de que todas las cargas fueron exitosas
            print("ARCHIVOS CARGADOS EXITOSAMENTE!!")
            ##para que el usuario pueda ingresar: su nombre o cadena de texto
            nombre=input()
        case 2:
            print("--------ESTADISTICA DE CURSOS---------")
            ##para que el usuario pueda ingresar su edad
            edad=int(input())
        case 3:
            print("------RENDIMIENTOS DE ESTUDIANTES-----")
        case 4:
            print("TOP 10 DE CURSOS CON MAYOR CANTIDAD DE ESTUDIANTES")
            ##
        case 5:
            print("------CURSO CON MAYOR REPROBACION------")
            ##
        case 6:
            print("gracias por usar el programa, saliedo...")

        case _:
            print("opcion incorrecta")