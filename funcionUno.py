# Declara una funcion que permita crear una lista de N estudiantes.

def crear_lista_estudiantes(cantidadEstudiantes):
    estudiantes=[]
    for i in range(cantidadEstudiantes):
        estudiantes={}
        estudiante["id"]= input ("id: ")
        estudiante["documento"]= input ("documento: ")
        estudiante["nombres"]= input ("nombre: ")
        estudiante["correo"]= input ("correo: ")
        estudiabte["telefono"]= input ("telefono: ")
        estudiante["promedio"]= input ("promedio: ")
        estudiante["semestre"]= input ("semestre: ")
        estudiante["esBecado"]= input ("esBecado: ")
        estudiantes.append(estudiante)
    return estudiantes

# Invocando la función.
crear_lista_estudiantes(1)
lista=crear_lista_estudiantes(5)
print(lista)
                    
    