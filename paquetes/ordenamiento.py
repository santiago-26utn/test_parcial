def hardcodear_vectores():
    lista = [123, 12, 34, 45, 56, 89]
    return lista

def ordenar_categorias():
    ordenar = ["ZANAHORIA","HOLA", "LLAMA", "APRENDER"]
    for i in range(len(ordenar)):
        for j in range(len(ordenar) - 1):
            if ordenar[j] > ordenar[j+1]:
                auxiliar = ordenar[j]
                ordenar[j] = ordenar[j+1]
                ordenar[j+1] = auxiliar
    for i in range(len(ordenar)):
        print(ordenar[i])