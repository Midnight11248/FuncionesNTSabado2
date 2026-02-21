# Crear una funcion que de forma aleatoria cree una lista de N nnotas (enteras) y devuelva esa lista.
import random
def generar_lista_notas(cantidadNotas):
    notas=[]
    for _ in range(cantidadNotas):    
        nota = random.randint(1,5)
        notas.append(nota)
    return notas    
# Invocando la función.
resultado=generar_lista_notas(100)
print(resultado)