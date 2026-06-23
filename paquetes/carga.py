def es_numero(valor: int):
    resultado = True
    for caracter in valor:
        if ord (caracter) < 47 or ord (caracter) > 58:
          resultado = False
    return resultado  
    

def cargar_descargas():
   descargas = []
   for i in range(8):
      cargado = False
      while cargado == False:
         valor = input(f"Ingrese descargas: {i + 1}")
         if es_numero(valor):
            numero = int(valor)
            if numero > 0:
               descargas.append(numero)
               cargado = True
            else:
               print("NO SE PERMITEN LETRAS NI NUMEROS NEGATIVOS")
         else:
            print("Solo se permiten numeros")
   return descargas   
               
