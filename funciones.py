#importamos la libreria random para generar numeros aleatorios
import random

def ristraerEmpleado(id,documento,contraseña): #Funcion para registrar un nuevo empleado
    empleado={} #Diccionario para almacenar los datos del empleado
    empleado["id"]=id
    empleado["nombre"]=nombre
    empleado["documento"]=documento
    empleado["contraseña"]=contraseña
    
    return empleado
#Funcion para registrar un nuevo empleado, se crea un diccionario para almacenar los datos del empleado, se asignan los valores ingresados a las claves correspondientes y se retorna el diccionario con los datos del empleado registrado
def acceder_plataforma(documento,documento_bd,contraseña,contraseña_bd): #Funcion para acceder a la plataforma
    for intento in range(1,3): #Permite 3 intentos para acceder a la plataforma
        if documento==documento_bd and contraseña==contraseña_bd: #Verifica si el documento y la contraseña son correctos , se crea una variable para comparar el documento y la contraseña ingresados con los almacenados en la base de datos
            print("👍Acceso concedido")
            return True #Si el documento y la contraseña son correctos, se concede el acceso y se retorna True
        else:
            print("😡 Documento o contraseña incorrectos. Intento {intento}")
    return False #Si se agotan los intentos, se retorna False indicando que el acceso ha sido denegado

#funcion para simular el acceso a la plataforma, se permite un máximo de 3 intentos para ingresar el documento y la contraseña correctos, si se ingresan correctamente se concede el acceso y se retorna True, de lo contrario se muestra un mensaje de error y se permite otro intento, si se agotan los intentos se retorna False indicando que el acceso ha sido denegado

def simular_medecion(numero_medidas,rango_inicial,rango_final):
    mediciones = [] #Lista para almacenar las medidas simuladas
    for _ in range (numero_medidas): #Genera el número de medidas especificado
        medida = random.randint(rango_inicial, rango_final) #Genera una medida aleatoria dentro del rango especificado
        mediciones.append(medida) #Agrega la medida generada a la lista de mediciones
    return mediciones #Retorna la lista de mediciones simuladas


#funcion para calcular el promedio de una lista de mediciones, se suma todas las mediciones y se divide por el número total de mediciones para obtener el promedio, se retorna el valor del promedio calculado
def calcular_promedio(mediciones): # Funcion para calcular el promedio de una lista de mediciones
    return sum(mediciones)/len(mediciones) #Se calcula el promedio sumando todas las mediciones y dividiendo por el número total de mediciones, se retorna el valor del promedio calculado


# funcion para clasificar la medida según el rango de referencia, se compara la medida con los límites del rango de referencia y se retorna una clasificación indicando si la medida es baja, normal o alta
def clasificar_medida(promedio):  # funcion para clasificar la medida según el rango de referencia
    if promedio > 0 and promedio < 250: #Si el promedio es menor a 80, se clasifica como baja
        print("apagar sistema")
    elif promedio >= 250 and promedio <= 400: #Si el promedio está entre 80 y 120, se clasifica como normal
        print("sistema estable")
    elif promedio > 400: #Si el promedio es mayor a 120, se clasifica como alta
        print("⏰Alarma, sistema inestable")
    else: #Si el promedio no es un valor válido, se muestra un mensaje de error
        print("revisar sus medidas")


        

        

    