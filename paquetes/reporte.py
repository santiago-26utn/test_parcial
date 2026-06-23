def mostrar_reporte(lista_reporte: list):
    if len(lista_reporte) == 0:
        print("primero debe cargar los datos")
    else:
        total = 0
        for i in range(len(lista_reporte)):
            total += lista_reporte[i]
        for i in range(len(lista_reporte)):
            porcentaje = (lista_reporte[i]) * 100 / total
            print(f"Porcenatjes de descargas: {porcentaje}")
            print(f"camntidad de categorias: {lista_reporte[i]} - descargas: {total}")
                   