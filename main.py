from paquetes import *

lista_descargas = []
salida = ""
while salida !=12:
    print("=" * 25)
    print("     -----MENU-----     ")
    print("=" * 25)
    print("1. CARGAR DESCARGAS")
    print("2. MOSTRAR REPORTE")
    print("3. MOSTRAR 8 %")
    print("4. MOSTRAR 12%")
    print("5. MOSTRAR 18%")
    print("6. CATEGORIAS CON ALTA DEMANDA")
    print("7. CATEGORIAS DDE DEMANDA MASIVA")
    print("8. CATEGORIAS POR ENCIMA DEL PROMNEDIO GENEARAl")
    print("8. CATEGORIAS CON MENOOR RENDIMIENTO")
    print("10. HARDCODEAR VECTORES")
    print("11. ORDENAR CATEGORIAS")
    print("12. SALIR")

    opciones = input("INGRESE UNA OPCION: ")
    match opciones:
        case "1":
            cargar_descargas()
        case "2":
            mostrar_reporte(lista_descargas)
        case "10":
            lista_descargas = hardcodear_vectores()
            print(f"LISTA HARDCODEADA CORRECTAMENTE: {lista_descargas}")

        case "11":
            lista_descargas = ordenar_categorias()
        case "12":
            break
        case _:
            print("OPCION INVALIDA, VUELVA A INTENTAR")
            
