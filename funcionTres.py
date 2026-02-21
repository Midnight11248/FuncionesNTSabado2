# Crear una funcion que reciba una lista de numeros enteros y calcule el promedio para retornarlo 
def calcular_promedio_notas(notas):
    
    # como recorrer una lista en python.
    """ suma=0
    for nota in notas:
        suma+=nota
    promedio=suma/len(notas)    
    return promedio """

    # otra forma de recorrer una lista en python.
    promedio=sum(notas)/len(notas)
    return promedio
        
notas=[1,1,2]
print(calcular_promedio_notas(notas))

