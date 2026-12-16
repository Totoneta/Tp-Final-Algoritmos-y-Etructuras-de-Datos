######################## INTEGRANTES ########################
# Tomas Godoy
# David Treccarichi
# Francisco Grandin
#############################################################

import random
import os
import pickle
import unicodedata
from getpass import getpass



# ######################## Clases #####################################
class Categoria():
    def __init__(self):
        self.NroCategoria = 0
        self.NombreCategoria = ""
        self.Pregunta = ""
        self.Estado = "A"

class Opcion():
    def __init__(self):
        self.NroCategoria = 0
        self.NroOpcion = 0
        self.Objeto = ""
        self.Valor = 0

class Jugador():
    def __init__(self):
        self.Nombre = ""
        self.Creditos = 0.0
        self.Juegos = [[0]* 4 for i in range(2)]

# ######################## Funciones Archivos #####################################
def abrirArchivos():
    global URL_JUGADORES, URL_CATEGORIAS, URL_OPCIONES
    global archivoJugador, archivoCategorias, archivoOpciones

    URL_JUGADORES = "./Jugadores.dat"
    URL_CATEGORIAS = "./Categorias.dat"
    URL_OPCIONES = "./Opciones.dat"
    
    #Archvio de jugadores
    if (os.path.exists(URL_JUGADORES)):
        archivoJugador = open(URL_JUGADORES, "r+b")
        print("Jugadores.dat existente")
    else:
        archivoJugador = open(URL_JUGADORES, "w+b")
        print("Jugadores.dat creado")

    #Archvio de Categorías
    if (os.path.exists(URL_CATEGORIAS)):
        archivoCategorias = open(URL_CATEGORIAS, "r+b")
        print("Categorias.dat existente")
    else:
        archivoCategorias = open(URL_CATEGORIAS, "w+b")
        print("Categorias.dat creado")

    #Archvio de Opciones
    if (os.path.exists(URL_OPCIONES)):
        archivoOpciones = open(URL_OPCIONES, "r+b")
        print("Opciones.dat existente")
    else:
        archivoOpciones = open(URL_OPCIONES, "w+b")
        print("Opciones.dat creado")
        
def cerrarArchivos():
    global archivoJugador, archivoCategorias, archivoOpciones
    
    archivoJugador.close()
    archivoCategorias.close()
    archivoOpciones.close()

def altaJugador(nomJugador):
    global URL_JUGADORES
    global archivoJugador

    if os.path.getsize(URL_JUGADORES) == 0:
        cantRegistros = 0
    else:
        archivoJugador.seek(0,0)
        registro = pickle.load(archivoJugador)
        tamRegistro = archivoJugador.tell()
        tamArchivo = os.path.getsize(URL_JUGADORES)
        cantRegistros = tamArchivo // tamRegistro

    jugador = Jugador()
    jugador.Nombre = nomJugador.ljust(30)
    jugador.Creditos = float(10000)
    jugador.Juegos = [[0] * 4 for i in range(2)]
    
    archivoJugador.seek(0,2)
    u = archivoJugador.tell()
    pickle.dump(jugador, archivoJugador)
    archivoJugador.flush()
    archivoJugador.seek(u,0)
    j = pickle.load(archivoJugador)
    
    ordenarArchivoJugador()

def ordenarArchivoJugador():
    global URL_JUGADORES
    global archivoJugador

    auxiliar1 = Jugador()
    auxiliar2 = Jugador()

    archivoJugador.seek(0,0)

    auxiliar1 = pickle.load(archivoJugador)
    tamRegistro = archivoJugador.tell()
    tamArchivo = os.path.getsize(URL_JUGADORES)
    cantRegistros = tamArchivo // tamRegistro    

    for i in range(cantRegistros - 1):
        for j in range(i + 1, cantRegistros):
            
            archivoJugador.seek(i * tamRegistro, 0)
            auxiliar1 = pickle.load(archivoJugador)
            archivoJugador.seek(j * tamRegistro, 0)
            auxiliar2 = pickle.load(archivoJugador)

            if auxiliar1.Nombre > auxiliar2.Nombre:
                archivoJugador.seek(i * tamRegistro, 0)
                pickle.dump(auxiliar2, archivoJugador)
                archivoJugador.flush()

                archivoJugador.seek(j * tamRegistro, 0)
                pickle.dump(auxiliar1, archivoJugador)
                archivoJugador.flush()

def ordenarArchivoJugadorCreditos():
    global URL_JUGADORES
    global archivoJugador

    auxiliar1 = Jugador()
    auxiliar2 = Jugador()

    archivoJugador.seek(0,0)

    auxiliar1 = pickle.load(archivoJugador)
    tamRegistro = archivoJugador.tell()
    tamArchivo = os.path.getsize(URL_JUGADORES)
    cantRegistros = tamArchivo // tamRegistro    

    for i in range(cantRegistros - 1):
        for j in range(i + 1, cantRegistros):
            
            archivoJugador.seek(i * tamRegistro, 0)
            auxiliar1 = pickle.load(archivoJugador)
            archivoJugador.seek(j * tamRegistro, 0)
            auxiliar2 = pickle.load(archivoJugador)

            if auxiliar1.Creditos < auxiliar2.Creditos:
                archivoJugador.seek(i * tamRegistro, 0)
                pickle.dump(auxiliar2, archivoJugador)
                archivoJugador.flush()

                archivoJugador.seek(j * tamRegistro, 0)
                pickle.dump(auxiliar1, archivoJugador)
                archivoJugador.flush()

def busquedaDicoJugador(n):
    global URL_JUGADORES
    global archivoJugador

    if os.path.getsize(URL_JUGADORES) == 0:
        return -1
    else:
        pos = 0

        archivoJugador.seek(0,0)
        registro = pickle.load(archivoJugador)

        tamRegistro = archivoJugador.tell()
        tamArchivo = os.path.getsize(URL_JUGADORES)
        cantRegistros = tamArchivo // tamRegistro

        primero = 0
        ultimo = cantRegistros -1
        medio = (primero + ultimo) // 2
        
        archivoJugador.seek(medio * tamRegistro, 0)
        registro = pickle.load(archivoJugador)
        nomJugador = registro.Nombre.rstrip()

        while nomJugador != n and primero < ultimo:
            
            if nomJugador > n:
                ultimo = medio - 1
            else:
                primero = medio + 1

            medio = (primero + ultimo) // 2

            # Validación de que el medio no sea negativo
            if(medio < 0):
                medio = 0
            pos = medio * tamRegistro                    

            archivoJugador.seek(pos, 0)
            registro = pickle.load(archivoJugador)
            nomJugador = registro.Nombre.rstrip()
        if nomJugador == n:
            return pos
        else:
            return -1

def modificarJugador(p,  cred, juegos):
    global URL_JUGADORES
    global archivoJugador
    
    if os.path.getsize(URL_JUGADORES) == 0:
        print("No hay jugadores registrados.")
    else:
        archivoJugador.seek(p, 0)
        jugador = pickle.load(archivoJugador)
        jugador.Creditos = cred
        jugador.Juegos = juegos
        archivoJugador.seek(p, 0)
        pickle.dump(jugador, archivoJugador)
        archivoJugador.flush()

def mostrarJugadores():
    global URL_JUGADORES
    global archivoJugador
    j = Jugador()
    archivoJugador.seek(0,0)
    while archivoJugador.tell() < os.path.getsize(URL_JUGADORES):
        j = pickle.load(archivoJugador)
        print(j.Nombre, j.Creditos, j.Juegos)
    input()
    
# ######################## Categorías #####################################

def busquedaDicoCategorias(n):
    global URL_CATEGORIAS
    global archivoCategorias
    n = quitarTildes(n).rstrip().capitalize()
    
    if os.path.getsize(URL_CATEGORIAS) == 0:
        return -1

    archivoCategorias.seek(0,0)
    registro = pickle.load(archivoCategorias)

    tamRegistro = archivoCategorias.tell()
    tamArchivo = os.path.getsize(URL_CATEGORIAS)
    cantRegistros = tamArchivo // tamRegistro

    primero = 0
    ultimo = cantRegistros - 1
    
    while (primero <= ultimo):
        medio = (primero + ultimo) // 2
        pos = medio * tamRegistro
        
        archivoCategorias.seek(pos, 0)
        registro = pickle.load(archivoCategorias)
        nomCategoria = registro.NombreCategoria.rstrip().capitalize()
        
        if nomCategoria == n:
            return pos
        elif nomCategoria < n:
            primero = medio + 1
        elif nomCategoria > n:
            ultimo = medio - 1
    return -1

def busquedaIDCategorias(id):
    global URL_CATEGORIAS
    global archivoCategorias
    
    id = intTransform(id)
    
    if os.path.getsize(URL_CATEGORIAS) == 0:
        return -1

    p = -1

    archivoCategorias.seek(0,0)
    registro = pickle.load(archivoCategorias)

    tamRegistro = archivoCategorias.tell()
    tamArchivo = os.path.getsize(URL_CATEGORIAS)
    cantRegistros = tamArchivo // tamRegistro
    
    for i in range(cantRegistros):        
        pos = i*tamRegistro
        archivoCategorias.seek(pos, 0)
        registro = pickle.load(archivoCategorias)
        
        idCategoria = registro.NroCategoria
        if (idCategoria == id):
            p = pos
        
    return p      

def ordenarArchivoCategorias():
    global URL_CATEGORIAS
    global archivoCategorias

    aux1 = Categoria()
    aux2 = Categoria()

    archivoCategorias.seek(0,0)
    aux1 = pickle.load(archivoCategorias)
    tamRegistro = archivoCategorias.tell()
    tamArchivo = os.path.getsize(URL_CATEGORIAS)
    cantRegistros = tamArchivo // tamRegistro    

    # Recorrer e intercambiar regstros
    for i in range(cantRegistros - 1):
        for j in range(i + 1, cantRegistros):
            
            archivoCategorias.seek(i * tamRegistro, 0)
            aux1 = pickle.load(archivoCategorias)

            archivoCategorias.seek(j * tamRegistro, 0)
            aux2 = pickle.load(archivoCategorias)

            if aux1.NombreCategoria.strip().capitalize() > aux2.NombreCategoria.strip().capitalize():
                archivoCategorias.seek(i * tamRegistro, 0)
                pickle.dump(aux2, archivoCategorias)
                archivoCategorias.flush()

                archivoCategorias.seek(j * tamRegistro, 0)
                pickle.dump(aux1, archivoCategorias)
                archivoCategorias.flush()

def altaCategoria():
    global URL_CATEGORIAS
    global archivoCategorias

    if os.path.getsize(URL_CATEGORIAS) == 0:
        cantRegistros = 0
    else:
        archivoCategorias.seek(0,0)
        registro = pickle.load(archivoCategorias)
        tamRegistro = archivoCategorias.tell()
        tamArchivo = os.path.getsize(URL_CATEGORIAS)
        cantRegistros = tamArchivo // tamRegistro

    categoria = Categoria()
    categoria.NroCategoria = cantRegistros + 1

    # Validación de existencia del nombre
    nombreCategoria = input("Ingrese el nombre de la categoría: ")
    while(nombreCategoria == ""):
        nombreCategoria = input("Nombre inválido. Ingrese nuevamente el nombre de la categoría: ")
    nombreFormateado = nombreCategoria.strip().capitalize()
    auxCat = busquedaDicoCategorias(nombreFormateado)

    while auxCat != -1:
        print("La nombre de categoría ya existe. Intente con otro.")
        nombreCategoria = input("Ingrese nuevamente el nombre de la categoría: ")
        while(nombreCategoria == ""):
            nombreCategoria = input("Nombre inválido. Ingrese nuevamente el nombre de la categoría: ")
        nombreFormateado = nombreCategoria.strip().capitalize()
        auxCat = busquedaDicoCategorias(nombreFormateado)

    nombreSinTildes = quitarTildes(nombreFormateado)
    categoria.NombreCategoria = nombreSinTildes[:30].ljust(30)

    preguntaCategoria = input(f"Ingrese la pregunta para la categoría {nombreSinTildes}: ")
    pregunaFormateada = preguntaCategoria.strip().capitalize()
    preguntaSinTildes = quitarTildes(pregunaFormateada)
    categoria.Pregunta = preguntaSinTildes[:50].capitalize().ljust(50)
    categoria.Estado = "A"
    
    # Guardado de Categoría
    archivoCategorias.seek(0,2)
    posGuardado = archivoCategorias.tell()
    pickle.dump(categoria, archivoCategorias)
    archivoCategorias.flush()
    
    # Verificación
    archivoCategorias.seek(posGuardado, 0)
    cat = pickle.load(archivoCategorias)
    print("N°: ", cat.NroCategoria,"Nombre: ", cat.NombreCategoria, "Pregunta: ", cat.Pregunta, "Estado: ", cat.Estado)
    input("Presione enter para continuar.")
    
    # Ordenar lista
    ordenarArchivoCategorias()

def mostrarCategorias():
    global URL_CATEGORIAS
    global archivoCategorias
    
    if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
        print("No hay categorías registradas.\n")
    else:
        archivoCategorias.seek(0, 0)
        categoria = pickle.load(archivoCategorias)
        tamRegistro = archivoCategorias.tell()
        tamArchivo = os.path.getsize(URL_CATEGORIAS)

        cantRegistros = 0
        if (tamRegistro != 0):
            cantRegistros = tamArchivo // tamRegistro

        # Listado
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"""\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|                                                                                                     |#|#|
|#|#|                                       \033[0mListado de categorias\033[32m                                         |#|#|
|#|#|                                       ¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯                                         |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|       |#|                                 |#|                                                       |#|#|
|#|#|   \033[0mID\033[32m  |#|        \033[0mNombre\033[32m                   |#|               \033[0mPregunta\033[32m                                |#|#|
|#|#|       |#|                                 |#|                                                       |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|  
""",end="")        
        for i in range(cantRegistros):
            pos = i * tamRegistro
            archivoCategorias.seek(pos, 0)
            categoria = pickle.load(archivoCategorias)
            if (categoria.Estado == "A"):
                print(f"""|#|#|   \033[0m{categoria.NroCategoria}\033[32m   |#|   \033[0m{categoria.NombreCategoria}\033[32m|#|    \033[0m{categoria.Pregunta}\033[32m |#|#|""")
        print(f"""\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#| \033[0m""")

def modificarCategoria():
    global URL_CATEGORIAS
    global archivoCategorias

    if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
        print("No hay categorias existentes. Dé de alta una para modificar.")
        input("Presione Enter para volver. ")
    else:
        mostrarCategorias()

        archivoCategorias.seek(0, 0)
        categoria = pickle.load(archivoCategorias)
        tamRegistro = archivoCategorias.tell()
        tamArchivo = os.path.getsize(URL_CATEGORIAS)

        cantRegistros = 0
        if (tamRegistro != 0):
            cantRegistros = tamArchivo // tamRegistro

        print("* Coloque -1 para volver")
        opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))
        while((opc > cantRegistros or opc < 1) and opc!=-1):
            print("* Coloque -1 para volver")
            opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))
            
        if ((opc * tamRegistro) <= tamArchivo and opc != -1):
            print("Entre")
            # Busqueda por ID
            for i in range(cantRegistros):
                pos = i * tamRegistro
                archivoCategorias.seek(pos, 0)
                categoria = pickle.load(archivoCategorias)
                if (categoria.NroCategoria == opc and categoria.Estado == "A"):
                    print(f"Categoria seleccionada: {categoria.NombreCategoria}")
                    # Nombre nuevo y validación
                    nombreNuevo = input("Ingrese el nuevo nombre: ")
                    while (nombreNuevo == ""):
                        nombreNuevo = input("Nombre inválido. Ingrese nuevamente el nuevo nombre: ")
                    categoria.NombreCategoria = nombreNuevo[:30].ljust(30).capitalize()
                    archivoCategorias.seek(pos, 0)
                    pickle.dump(categoria, archivoCategorias)
                    archivoCategorias.flush()
                    print("¡Nombre modificado exitosamente!")
                elif(categoria.NroCategoria == opc and categoria.Estado == "I"):
                    mostrarCategorias()
                    print("* Coloque -1 para volver")
                    opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría de la lista: "))
                    while((opc > cantRegistros or opc < 1) and opc!=-1):
                        print("* Coloque -1 para volver")
                        opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))

def bajaCategoria():
    global URL_CATEGORIAS
    global archivoCategorias


    if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
        print("No hay categorias existentes. Dé de alta alguna.")
        input("Presione Enter para volver. ")
    else:
        archivoCategorias.seek(0, 0)
        categoria = pickle.load(archivoCategorias)
        tamArchivo = os.path.getsize(URL_CATEGORIAS)
        tamRegistro = archivoCategorias.tell()
        cantRegistros = tamArchivo // tamRegistro

        mostrarCategorias()

        print("* Coloque -1 para volver")
        opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))
        while((opc > cantRegistros or opc < 1) and opc != -1):
            print("* Coloque -1 para volver")
            opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))
        if (opc != -1):
            # Busqueda por ID
            for i in range(cantRegistros):
                if (opc != -1):
                    pos = i * tamRegistro
                    archivoCategorias.seek(pos, 0)
                    categoria = pickle.load(archivoCategorias)
                    
                    if (categoria.NroCategoria == opc):

                        if (categoria.Estado == "A"):
                            categoria.Estado = "I"
                            archivoCategorias.seek(pos, 0)
                            pickle.dump(categoria, archivoCategorias)
                            archivoCategorias.flush()

                            print(f"Categoria seleccionada: {categoria.NombreCategoria}")
                            print("¡El estado de la categoría cambió a incativo exitosamente!")
                            input("Presiona Enter para volver.")

                        elif (categoria.Estado == "I"):
                            mostrarCategorias()
                            print("Esa categoría se encuentra inactiva actualmente.")

                            print("* Coloque -1 para volver")
                            opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))
                            while((opc > cantRegistros or opc < 1) and opc != -1):
                                print("* Coloque -1 para volver")
                                opc = intTransform(input("Ingrese un N° que pertenezca a un ID de una categoría: "))

# ######################## Opciones #####################################

def validacioneCategoria(p):
    global URL_CATEGORIAS
    global URL_OPCIONES
    global archivoCategorias
    global archivoOpciones

    archivoCategorias.seek(p, 0)
    categoria = pickle.load(archivoCategorias)

    if (categoria.Estado == "A"):
        return True
    else:
        return False

def altaOpciones():
    global URL_CATEGORIAS
    global URL_OPCIONES
    global archivoCategorias
    global archivoOpciones

    
    if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
        print("No hay categorías registradas.\n")
        print("Debe crear una categoría para poder crear opciones.")
        input("Presione Enter para volver. ")
    else:
        mostrarCategorias()
        
        id = intTransform(input("Ingrese el ID de la categoría deseada para dar de alta una opción: ")) 
        posCategoria = busquedaIDCategorias(id)

        while posCategoria == -1 or validacioneCategoria(posCategoria) != True:
            print("pos" , posCategoria)
            print("El ID ingresado no existe. Intente nuevamente.")
            id = intTransform(input("Ingrese el ID de la categoría deseada para dar de alta una opción: "))
            posCategoria = busquedaIDCategorias(id)

        archivoCategorias.seek(posCategoria, 0)
        categoria = pickle.load(archivoCategorias)

        print("Categoria seleccionada:", categoria.NombreCategoria)

        #Ingreso de datos Opcion
        objeto = input("Ingrese nombre de objeto: ")
        while objeto == "":
            objeto = input("Nombre invalido. Intente nuevamente. ")

        valor = intTransform(input("Ingrese valor numerico: "))

        cantRegOpciones = 0
        if os.path.exists(URL_OPCIONES) and os.path.getsize(URL_OPCIONES) > 0:
            archivoOpciones.seek(0, 0)
            tamArchOpciones = os.path.getsize(URL_OPCIONES)
            while archivoOpciones.tell() < tamArchOpciones:
                pickle.load(archivoOpciones)
                cantRegOpciones += 1
        
        opcion = Opcion()
        opcion.NroCategoria = id
        opcion.NroOpcion    = cantRegOpciones + 1
        opcion.Objeto       = objeto[:30].capitalize().ljust(30)
        opcion.Valor        = valor

        # Guardado de Opcion
        archivoOpciones.seek(0,2)
        posGuardado = archivoOpciones.tell()
        pickle.dump(opcion, archivoOpciones)
        archivoOpciones.flush()
            
        # Verificación
        archivoOpciones.seek(posGuardado, 0)
        cat = pickle.load(archivoOpciones)
        print("NroCat: ", cat.NroCategoria,"NroOpcion: ", cat.NroOpcion, "Objeto: ", cat.Objeto, "Valor: ", cat.Valor)
            
            
        input("Preisone Enter para finalizar.")

def consultaOpciones():
    global URL_CATEGORIAS
    global URL_OPCIONES
    global archivoCategorias
    global archivoOpciones

    if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
        print("No hay categorías registradas.\n")
        print("Debe crear una categoría para poder crear opciones.")
        input("Presione Enter para volver. ")
    else:
        mostrarCategorias()

        id = intTransform(input("Ingrese el ID de la categoría deseada para dar de alta una opción: ")) 
        posCategoria = busquedaIDCategorias(id)
        
        while posCategoria == -1 or validacioneCategoria(posCategoria) != True:
            print("El ID ingresado no existe. Intente nuevamente.")
            id = intTransform(input("Ingrese el ID de la categoría deseada para ver sus opciones: "))
            posCategoria = busquedaIDCategorias(id)
        
        archivoCategorias.seek(posCategoria, 0)
        categoria = pickle.load(archivoCategorias)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print(f"""\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|                                                                     |#|#|
|#|#|   Categoria seleccionada: \033[0m{categoria.NombreCategoria}\033[32m\t\t  |#|#|
|#|#|   Pregunta: \033[0m{categoria.Pregunta}\033[32m      |#|#|     
|#|#|                                                                     |#|#|                             
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|                                   |#|                               |#|#|
|#|#|   \033[0mObjeto\033[32m          \t\t|#|\033[0m   Valor\033[32m \t\t\t  |#|#|
|#|#|                                   |#|                               |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|  
""",end="") 
        
        mostrarOpciones(id)
        input("\033[33mPresione Enter para continuar. \033[0m")



def mostrarOpciones(id):
    global URL_OPCIONES
    global archivoOpciones

    if not os.path.exists(URL_OPCIONES) or os.path.getsize(URL_OPCIONES) == 0:
        print("No hay opciones registradas para esta categoría.\n")
        input("Presione Enter para volver. ")
    else:
        archivoOpciones.seek(0, 0)
        tamArchivo = os.path.getsize(URL_OPCIONES)
        
        hayOpciones = False
        while archivoOpciones.tell() < tamArchivo:
            posActual = archivoOpciones.tell()
            opcion = pickle.load(archivoOpciones)

            if opcion.NroCategoria == id:
                print(f"""\033[32m|#|#|   \033[0m{opcion.Objeto}\033[32m  |#|   \033[0m{opcion.Valor}\033[32m \t\t\t  |#|#|""")
                hayOpciones = True
        
        if not hayOpciones:
            print("\033[31mNo hay opciones registradas para esta categoría.\033[0m")
            
        print("|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|")
    
    

# ######################## Funciones Predeterminadas #####################################

def intTransform (num):
    valido = 0
    while (valido == 0):
        try:
            num = int(num)
            valido = 1
        except ValueError:
            print(f"Intente nuevamente.")
            num = input("Ingrese una opción válida: ")
    return num

def mi_Len(arr):
    contador = 0
    
    while (contador <10) and (arr[contador] != 0):
        contador += 1
    return contador

def lenString(arr):
    contador = 0
    while (contador <10) and (arr[contador] != ""):
        contador += 1
    return contador

def mi_Append(arr, elemento):
    listanueva = [0] * (mi_Len(arr) + 1)
    for item in range(mi_Len(arr)):
        listanueva[item] = arr[item]
    listanueva[mi_Len(arr)] = elemento
    return listanueva

def salir():
    cerrarArchivos()
    print('\n ¡GRACIAS POR USAR NUESTRO SISTEMA!')
    
def quitarTildes(texto):
    texto = unicodedata.normalize('NFKD', texto)
    return "".join([c for c in texto if not unicodedata.combining(c)])

# ######################## Validaciones #####################################
def validacionApuesta (creditos):
    valido = 0
    while (valido == 0):
        try:
            apuesta = float(input(f"Ingrese el dinero a apostar. Recuerde no puede ser mayor a ${creditos}: \n"))
            valido = 1    
        except ValueError:
            print(f"Intente nuevamente.")
        
    return apuesta
# ######################## Menús #####################################
def advertenciaDeUso():

    os.system('cls' if os.name == 'nt' else 'clear')
    print("""\033[31m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|                                                                 |#|#|  
|#|#|     Los juegos de apuesta están prohibidos para los menores     |#|#|
|#|#|                  y son perjudicial para la salud                |#|#|   
|#|#|                                                                 |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
""")    

def MenuGeneral():
    os.system('cls' if os.name == 'nt' else 'clear')

    print("""
\033[32m 
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#                                                                                 #|#|
|#|#\033[37m        __                 __          /\\      ___                 __          \033[32m  #|#|
|#|#\033[37m      #|  |  __ __   ____ |  | __   #_(__)/ #|   |   ____   ____ |__| ____     \033[32m  #|#|
|#|#\033[37m      #|  | |  |  \\_/ ___\\|  |/ /  #/    \\  #|   |  /  _ \\ / ___\\|  |/ ___\\    \033[32m  #|#|
|#|#\033[37m      #|  |_|  |  /\\  \\___|    <  #|   |  \\ #|   |_(  <_> ) /_/  >  \\  \\___    \033[32m  #|#|
|#|#\033[37m      #|____/____/  \\___  >__|_ \\ #|___|  / #|____/\\____/\\___  / |__|\\___  >   \033[32m  #|#|
|#|#\033[37m                        \\/     \\/       \\/              /_____/          \\/    \033[32m  #|#|
|#|#                                                                                 #|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|                                                                               |#|#|
|#|#|                              ¡Bienvenido!                                     |#|#|
|#|#|                               ¯¯¯¯¯¯¯¯¯¯                                      |#|#|
|#|#|    \033[37m Selecciona el juego colocando su letra correspondiente (Ej: A):\033[32m           |#|#|
|#|#|    \033[37m A - Juego del menor-mayor                                     \033[32m            |#|#|
|#|#|    \033[37m B - Adivinar el número secreto                                \033[32m            |#|#|
|#|#|    \033[37m C - BlackJack                                                 \033[32m            |#|#|
|#|#|    \033[37m D - Par o impar                                               \033[32m            |#|#|
|#|#|    \033[37m E - Reporte                                                   \033[32m            |#|#|
|#|#|    \033[37m F - Administración                                            \033[32m            |#|#|
|#|#|    \033[37m S - Salir del programa                                        \033[32m            |#|#|
|#|#|                                                                               |#|#|
|#|#|                                                                               |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    """)

def menuAdministracion():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"""\033[32m
    Administración de juegos:\033[0m

    1 - Administrar Categorías
    2 - Administrar Opciones
    3 - Volver al menú principal
""")

def menuAdministracionCategorias():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"""\033[32m
    Administración de Categorias:\033[0m

    1 - Alta
    2 - Modificación
    3 - Baja
    4 - Volver
""")

def menuAdministracionOpciones():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"""\033[32m
    Administración de Opciones:\033[0m

    1 - Alta
    2 - Consulta
    3 - Volver
""")

def InicioMayorMenor():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
\033[32m          
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#||#|#||#|#||#|#||#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#||#|#||#|#||#|#||#|#|#|#| 
|#|#                                                                                                         #|#|
|#|#\033[37m       _    _                                                                            _________      \033[32m #|#|
|#|#\033[37m     #| \\  / \\  _____  ___.__. ___________     ____      _____   ____   ____   __________\\_____   \\     \033[32m #|#|
|#|#\033[37m     #|  \\/   \\ \\__ \\ <   |  |/  _ \\_  __ \\  #/  _ \\   #/     \\_/ __ \\ /    \\ /  _ \\_  __ \\ /   __/      \033[32m#|#| 
|#|#\033[37m     #|  /\\    \\ / __\\.\\___  (  <_> )  | \\/  (  <_> ) #|  Y Y  \\  ___/|   |  (  <_> )  | \\/|   |         \033[32m#|#| 
|#|#\033[37m     #|_|  |_   (____  / ____|\\____/|__|     #\\____/  #|__|_|  /\\___  >___|  /\\____/|__|   |___|         \033[32m#|#| 
|#|#\033[37m             \\/      \\/\\/                                    \\/     \\/     \\/              <___>         \033[32m#|#| 
|#|#                                                                                                         #|#| 
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#||#|#||#|#||#|#||#|#|#|#| 
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#||#|#||#|#||#|#||#|#|#|#| 
    """)

def InicioNumeroSecreto():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
    \033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#                                                                                           #|#|
|#|#\033[37m       ____   __                     _________                            __               \033[32m#|#|
|#|#\033[37m      #\\   \\ \\  | _____  ____      #/   _____/ ____   ___________   _____/  |_  ____       \033[32m#|#|
|#|#\033[37m      #/ |\\ \\ | ||  __ \\/  _ \\     #\\_____  \\_/ __ \\_/ ___\\_  __ \\_/ __ \\   __\\/  _ \\      \033[32m#|#|
|#|#\033[37m     #/  | \\ \\| ||  | \\(  <_> )    #/        \\  ___/\\  \\___|  | \\/\\  ___/|  | (  <_> )     \033[32m#|#|
|#|#\033[37m     #\\__|  \\__  /__|   \\____/ *  #/_______  /\\___  >\\___  >__|    \\___  >__|  \\____/      \033[32m#|#|
|#|#\033[37m               \\/                          \\/     \\/     \\/            \\/                  \033[32m#|#|
|#|#                                                                                           #|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|

    """)   

def InicioBlackJack():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
        \033[32m
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    |#|#                                                                                           #|#|
    |#|#\033[37m            __________.__                __        ____.              __                   \033[32m#|#|
    |#|#\033[37m            \\______   \\  |_____    ____ |  | __   |    |____    ____ |  | __               \033[32m#|#|
    |#|#\033[37m            |   ||  _/  | \\__  \\ _/ ___\\|  |/ /   |    \\__  \\ _/ ___\\|  |/ /               \033[32m#|#|
    |#|#\033[37m            |   ||   \  |__/ __ \\  \\___ |    </\\__|    |/ __ \\  \\___|      <               \033[32m#|#|
    |#|#\033[37m            |______  /____(____  /\\___  >__|_ \\________(____  /\\___  >__|_ \\               \033[32m#|#|
    |#|#\033[37m                   \\/          \\/     \\/     \\/             \\/     \\/     \\/               \033[32m#|#|
    |#|#                                                                                           #|#|
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    
""")  

def InicioParOImpar():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
    \033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#                                                                                 #|#|
|#|#\033[37m      __________                            __                                   \033[32m#|#|
|#|#\033[37m     #\\______   \\_____ _______     ____   #|__| _____ ___________ _______        \033[32m#|#|
|#|#\033[37m      #|     ___/\\__  \\ \\  __ \\  #/  _ \\  #|  |/     \\ \\___ \\__  \\ \\  __ \\       \033[32m#|#|
|#|#\033[37m      #|    |     / __ \\|  | \\/  (  <_> ) #|  |  Y Y  \\  |_> > __ \\|  | \\/       \033[32m#|#|
|#|#\033[37m      #|____|    (____  /__|     #\\____/  #|__|__|_|  /   __(____  /__|          \033[32m#|#|
|#|#\033[37m                      \\/                            \\/|__|       \\/              \033[32m#|#|
|#|#                                                                                 #|#| 
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#| 
    """)      
######################## Reglas de Juegos ########################

def ReglasMayorMenor():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""
\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#                                                                                               \033[32m#|#|
|#|#\033[37m    REGLAS DE MAYOR O MENOR:                                                                   \033[32m#|#|       
|#|#                                                                                               \033[32m#|#|
|#|#\033[37m    El sistema genera un número aleatorio inicial entre 1 y 1000.                              \033[32m#|#|
|#|#\033[37m    Tú deberás escribir si el siguiente número será 'mayor' o 'menor'.                           \033[32m#|#|
|#|#\033[37m    Si \033[32maciertas\033[37m sumas 1 punto.                                                                 \033[32m#|#|           
|#|#\033[37m    Si te \033[31mequivocas\033[37m vuelves a 0 puntos.                                                        \033[32m#|#|
|#|#\033[37m    * En todos los juegos se guarda el mejor puntaje obtenido (Apartado: E - Reportes) *       \033[32m#|#|
|#|#                                                                                               \033[32m#|#|
|#|#\033[37m    Para volver al menú, escribe 'salir' en cualquier momento.                                 \033[32m#|#|
|#|#                                                                                               \033[32m#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m          
    """)
    input("\033[33m    Presiona Enter para comenzar a jugar. \033[0m \n")

def ReglasNumeroSecreto():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#\033[37m                                                                                                     \033[32m#|#|
|#|#\033[37m\tREGLAS DE NÚMERO SECRETO:                                                                        \033[32m#|#|
|#|#\033[37m                                                                                                     \033[32m#|#|
|#|#\033[37m\tLa computadora piensa un número entre 1 y 100.                                                   \033[32m#|#|
|#|#\033[37m\tTu deberás ingresar otro número entre 1 y 100 intentando adivinar el generado por la máquina.    \033[32m#|#|
|#|#\033[37m\tEn cada intento fallido, el sistema indicará si el número secreto es mayor o menor               \033[32m#|#|
|#|#\033[37m\tal que vos ingresaste.                                                                           \033[32m#|#|
|#|#\033[37m\tTendrás 5 intentos para adivinarlo.                                                              \033[32m#|#|
|#|#                                                                                                     \033[32m#|#|
|#|#\033[31m    Pierdes\033[37m si se te agotan los intentos.                                                            \033[32m#|#|
|#|#\033[37m    Si aciertas antes de agotarlos,\033[32m ¡GANAS! \033[37m                                                         \033[32m#|#|
|#|#\033[37m    * En todos los juegos se guarda el mejor puntaje obtenido (Apartado: E - Reportes) *             \033[32m#|#|
|#|#                                                                                                     \033[32m#|#|
|#|#\033[37m    Para volver al menú, escriba 'salir'.                                                            \033[32m#|#|
|#|#                                                                                                     \033[32m#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m
    """)
    input("\033[33m    Presiona Enter para comenzar a jugar. \033[0m \n")

def ReglasBlackJack():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#\033[37m                                                                                                         \033[32m#|#|
|#|#\033[37m\tREGLAS DEL BLACKJACK:                                                                                \033[32m#|#|
|#|#\033[37m                                                                                                         \033[32m#|#|
|#|#\033[37m\tEl objetivo es conseguir una mano con un valor total lo más cercano posible a 21 sin excederlo.      \033[32m#|#|
|#|#\033[37m\tCada carta tiene un valor asignado: las cartas del 2 al 10 valen su número, las figuras (J, Q, K) \033[32m#|#|
|#|#\033[37m\tvalen 10 y el As puede valer 1 o 11.                                                                 \033[32m#|#|
|#|#                                                                                                         \033[32m#|#| 
|#|#\033[37m\tEn tu turno el juego te dará dos cartas al azar y sumará sus puntos, tambien te mostrará las         \033[32m#|#|
|#|#\033[37m\tcartas del crupier. Luego te preguntará si deseas tomar otra carta ('pedir') o si deseas             \033[32m#|#|
|#|#\033[37m    plantarte con las cartas disponibles ('plantarse').                                                  \033[32m#|#|
|#|#\033[37m    Si te pasas de 21, o el crupier suma mas que tus puntos, pierdes.                                    \033[32m#|#|
|#|#\033[37m    Si en cambio, el crupier se pasa de 21, o sumas mas que él ganas.                                    \033[32m#|#|
|#|#\033[37m    En caso de poseer los mismos puntos, se considera un empate.                                         \033[32m#|#|
|#|#                                                                                                         \033[32m#|#|                                                                                                 \033[32m#|#|
|#|#                                                                                                         \033[32m#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m
    """)
    input("\033[33m    Presiona Enter para comenzar a jugar. \033[0m \n")

def ReglasParOImpar():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("""\033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#\033[37m                                                                                                 \033[32m#|#|
|#|#\033[37m    REGLAS DE PAR O IMPAR:                                                                       \033[32m#|#|
|#|#\033[37m                                                                                                 \033[32m#|#|          
|#|#\033[37m    El programa tira 2 dados y suma ambos resultados (Dado de 6 caras: 1 al 6).                  \033[32m#|#|
|#|#\033[37m    Sin ver los resultados de los dados deberás indicar si la suma de los números es par o impar.\033[32m#|#|
|#|#\033[37m                                                                                                 \033[32m#|#|          
|#|#\033[37m    Si \033[32maciertas\033[37m sumas 1 punto.                                                                   \033[32m#|#|
|#|#\033[37m    Si \033[31mte equivocas\033[37m vuelves a 0 puntos.                                                          \033[32m#|#|
|#|#\033[37m    * En todos los juegos se guarda el mejor puntaje obtenido(Apartado: E - Reportes) *          \033[32m#|#|
|#|#\033[37m                                                                                                 \033[32m#|#|        
|#|#\033[37m    Para volver al menú, escriba 'salir'.                                                        \033[32m#|#|
|#|#\033[37m                                                                                                 \033[32m#|#|          
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|          
    """)
    input("\033[33m    Presiona Enter para comenzar a jugar. \033[0m \n")
    
######################## JUEGOS ########################

######################## A - Mayor a menor ########################
def JuegoMayorMenor():
    global URL_JUGADORES
    global URL_CATEGORIAS
    global URL_OPCIONES
    
    global archivoJugador
    global archivoCategoria
    global archivoOpcion

    finDeJuego = 0 
    
    # Menú del juego y nombre usuario
    InicioMayorMenor()
    nombreUsuario = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()
    posicion = busquedaDicoJugador(nombreUsuario)

    # Validación de existencia y cantidad de users
    if posicion != -1:
        # User existente
        print(f"\033[32m Bienvenido nuevamente {nombreUsuario}!")
        
    else:
        print(f"\033[32m Bienvenido {nombreUsuario}!")
        altaJugador(nombreUsuario)
        posicion = busquedaDicoJugador(nombreUsuario)

    input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")                            
    
    archivoJugador.seek(posicion, 0)
    jugador = pickle.load(archivoJugador)
    creditos = jugador.Creditos
    tamRegistroJugador = archivoJugador.tell()
    tamArchivoJugador = os.path.getsize(URL_JUGADORES)
    cantRegistrosJugadores = tamArchivoJugador // tamRegistroJugador

    if (creditos == 0.0):    
        print(f"\n\033[31m¡Error!\033[0m No tienes créditos para apostar.")
        input("Presiona enter para volver al menú principal.")
        finDeJuego = 1

    os.system('cls' if os.name == 'nt' else 'clear')
    if(finDeJuego == 0):
        print(f"""
    A - Iniciar juego
    B - Ver reglas
    C - Volver al menu
    """)
        
        opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
        while(opcionmenujuego!="a" and opcionmenujuego!="b" and opcionmenujuego!="c"):
            print("Ingrese una opción válida.")
            opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
        
        # Opciones del menú del juego
        if (opcionmenujuego == 'a'):
            finDeJuego= 0
        else:
            if(opcionmenujuego == 'b'):
                ReglasMayorMenor()
                finDeJuego = 0
            else:
                finDeJuego = 1

    # Comienzo del juego
    while(finDeJuego == 0 and creditos > 0.0):                        
        #Validación de apuesta
        Apuesta = validacionApuesta(creditos)  
        while Apuesta > creditos:
            print(f"\n\033[31m¡Error!\033[0m No puedes apostar más de lo que tienes. Tus créditos son: ${creditos}.")
            Apuesta = validacionApuesta(creditos)
        
        if not os.path.exists(URL_CATEGORIAS) or os.path.getsize(URL_CATEGORIAS) == 0:
            input("No hay categorías registradas. Se de deben crear categorias antes de jugar.\n")
            finDeJuego = 1
        else:
            if not os.path.exists(URL_OPCIONES) or os.path.getsize(URL_OPCIONES) == 0:
                input("No hay opciones registradas. Se de deben crear opciones antes de jugar:\n")
                finDeJuego = 1
            else:
                archivoCategorias.seek(0, 0)

                # Listado de cátegorias
                os.system('cls' if os.name == 'nt' else 'clear')        
                print("Listado de categorías:\n")
                mostrarCategorias()

                # INFO CATEGORIAS #
                auxCat = None
                catSelecPos = -1
                # INFO CATEGORIAS #

                # Selección de categoría del usuario y validación
                opc = intTransform(input("\nSeleccione un ID de categoría: "))
                while(catSelecPos == -1):
                    catSelecPos = busquedaIDCategorias(opc)

                    if catSelecPos != -1:
                        archivoCategorias.seek(catSelecPos , 0)
                        auxCat = pickle.load(archivoCategorias)
                        if (auxCat.Estado != "A"):
                            catSelecPos = -1

                    if catSelecPos == -1:
                        print("Ingrese una opción válida.")
                        opc = intTransform(input("\nSeleccione un ID de categoría: "))

                # Opciones aleatorias
                archivoOpciones.seek(0, 0)
                tamArchivoOpciones = os.path.getsize(URL_OPCIONES)
                
                cantMatches = 0
                while archivoOpciones.tell() < tamArchivoOpciones:
                    temp = pickle.load(archivoOpciones)
                    if temp.NroCategoria == auxCat.NroCategoria:
                        cantMatches += 1

                if cantMatches < 2:
                    print("\033[31mNo hay suficientes opciones (se necesitan al menos 2) en esta categoría para jugar.\033[0m")
                    input("Presione Enter para volver al menu principal.")
                    finDeJuego = 1
                else:
                    aciertos = 0
                    ronda = 1
                    sinOpciones = False

                    # Sortear un índice al azar entre 0 y cantMatches - 1
                    indiceAzar1 = random.randint(0, cantMatches - 1)

                    # Buscar la primera opción de forma secuencial
                    archivoOpciones.seek(0, 0)
                    encontrados = 0
                    auxOpc = None
                    while archivoOpciones.tell() < tamArchivoOpciones and auxOpc is None:
                        temp = pickle.load(archivoOpciones)
                        if temp.NroCategoria == auxCat.NroCategoria:
                            if encontrados == indiceAzar1:
                                auxOpc = temp
                            encontrados += 1

                    # 2. BUCLE DE LAS 6 RONDAS
                    while ronda <= 6 and not sinOpciones:
                        # Sortear un índice para la segunda opción (asegurando que sea distinto al primero)
                        indiceAzar2 = random.randint(0, cantMatches - 1)
                        while indiceAzar2 == indiceAzar1 and cantMatches > 1:
                            indiceAzar2 = random.randint(0, cantMatches - 1)

                        # Buscar la segunda opción de forma secuencial
                        archivoOpciones.seek(0, 0)
                        encontrados = 0
                        auxOpc2 = None
                        while archivoOpciones.tell() < tamArchivoOpciones and auxOpc2 is None:
                            temp = pickle.load(archivoOpciones)
                            if temp.NroCategoria == auxCat.NroCategoria:
                                if encontrados == indiceAzar2:
                                    auxOpc2 = temp
                                encontrados += 1

                        if auxOpc2 is None or auxOpc2.Objeto == auxOpc.Objeto:
                            print("\033[31mNo hay suficientes opciones distintas para continuar el juego.\033[0m")
                            sinOpciones = True
                        else:
                            os.system('cls' if os.name == 'nt' else 'clear')

                            # Pantalla de la ronda
                            print(f"""\033[32m
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    |#|#|  RONDA {ronda} DE 6                     ACIERTOS ACTUALES: {aciertos}            |#|#|
    |#|#|  Categoría seleccionada: \033[0m{auxCat.NombreCategoria}\033[32m
    |#|#|  Pregunta: \033[0m{auxCat.Pregunta}\033[32m
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
    |#|#|  [ 1 ] \033[0m{auxOpc.Objeto}\033[32m
    |#|#|  [ 2 ] \033[0m{auxOpc2.Objeto}\033[32m
    |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|  
    \033[0m""")

                            # Respuesta del usuario
                            resp = input("Seleccione la opción correcta (1 o 2): ")
                            while resp != "1" and resp != "2":
                                print("\033[31mOpción inválida.\033[0m")
                                resp = input("Seleccione la opción correcta (1 o 2): ")

                            # Verificación de la respuesta ganadora
                            if auxOpc.Valor >= auxOpc2.Valor:
                                opcionCorrecta = "1"
                            else:
                                opcionCorrecta = "2"

                            # Revelación de valores reales
                            print("\n-----------------------------------------------------")
                            print(f"VALORES REALES: {auxOpc.Objeto}: {auxOpc.Valor} | {auxOpc2.Objeto}: {auxOpc2.Valor}")

                            if resp == opcionCorrecta:
                                aciertos += 1
                                print("\033[32m¡Respuesta CORRECTA! Sumas 1 punto.\033[0m")
                            else:
                                print("\033[31m¡Respuesta INCORRECTA! No sumas puntos.\033[0m")
                            print("-----------------------------------------------------")

                            auxOpc = auxOpc2
                            indiceAzar1 = indiceAzar2
                            ronda += 1

                            input("\nPresione Enter para continuar a la siguiente ronda...")

                    # Resultado y registro del mismo
                    if not sinOpciones:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print(f"Partida finalizada. Tuviste {aciertos} aciertos sobre 6.")

                        if aciertos >= 4:
                            creditos += Apuesta
                            jugador.Creditos = creditos
                            jugador.Juegos[0][0] += 1
                            print(f"\033[32m¡GANASTE! Sumas ${Apuesta}.\033[0m")
                        else:
                            creditos -= Apuesta
                            jugador.Creditos = creditos
                            jugador.Juegos[1][0] += 1
                            print(f"\033[31mPERDISTE. Pierdes ${Apuesta}.\033[0m")

                        # Almacenado
                        archivoJugador.seek(posicion * tamRegistroJugador, 0)
                        pickle.dump(jugador, archivoJugador)
                        archivoJugador.flush()

                        print(f"Tus créditos actuales son: ${jugador.Creditos}")

                        opcContinuar = input("\n¿Desea jugar otra partida? (S/N): ").lower()
                        if opcContinuar != 's':
                            finDeJuego = 1


######################## B - Número secreto ########################
    
def JuegoNumeroSecreto():
    global archivoJugador

    IntentosRestantes = 6
    nroAleatorio = random.randint(1,100)
    finDeJuego = 0
    
    # Menú del juego y nombre usuario       
    InicioNumeroSecreto()
    nombreUsuario = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()

    posicion = busquedaDicoJugador(nombreUsuario)

    # Validación de existencia y cantidad de users
    if posicion != -1:        
        print(f"\033[32m Bienvenido nuevamente {nombreUsuario}!")
                
    else:
        print(f"\033[32m Bienvenido {nombreUsuario}!")
        altaJugador(nombreUsuario)
        posicion = busquedaDicoJugador(nombreUsuario)       

    input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")

    archivoJugador.seek(posicion, 0)
    jugador = pickle.load(archivoJugador)
    creditos = jugador.Creditos
    tamRegistroJugador = archivoJugador.tell()
    tamArchivoJugador = os.path.getsize(URL_JUGADORES)
    cantRegistrosJugadores = tamArchivoJugador // tamRegistroJugador

    if(finDeJuego == 0):            
        print(f"""
    A - Iniciar juego
    B - Ver reglas
    C - Volver al menu
        """)
                    
        opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
        while(opcionmenujuego!="a" and opcionmenujuego!="b" and opcionmenujuego!="c"):
            print("Ingrese una opción válida.")
            opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()

        # Opciones del menú del juego
        if (opcionmenujuego == 'a'):
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            ReglasNumeroSecreto()
            finDeJuego = 0
        else:
            finDeJuego = 1
    
        if (creditos == 0.0):    
            print(f"\n\033[31m¡Error!\033[0m No tienes créditos para apostar.")
            input("Presiona enter para volver al menú principal.")
            finDeJuego = 1

    while(finDeJuego == 0):

        os.system('cls' if os.name == 'nt' else 'clear')
        #Validación de apuesta
        Apuesta = validacionApuesta(creditos)  
        while Apuesta > creditos:
            print(f"\n\033[31m¡Error!\033[0m No puedes apostar más de lo que tienes. Tus créditos son: ${creditos}.")
            Apuesta = validacionApuesta(creditos)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m")
        # Petición y Validación de Tipo de dato ingresado        
        nroIngresado = input("\033[33mIngrese un número: \033[0m")
        valido = 0
        while (valido == 0):
            try:
                nroIngresado = int(nroIngresado)
                valido = 1
            except ValueError:
                print(f"Intente nuevamente.")
                nroIngresado = input("\033[33mIngrese un número: \033[0m")
                
        # Validación por rango
        while(nroIngresado < 1 or nroIngresado > 100):
            print("El número ingresado debe estar entre 1 y 100.")
            print("\033[33mIngrese otro número:\033[0m")
            nroIngresado = input("\033[33mIngrese un número: \033[0m")
            valido = 0
            while (valido == 0):
                try:
                    nroIngresado = int(nroIngresado)
                    valido = 1
                except ValueError:
                    print(f"Intente nuevamente.")
                    nroIngresado = input("\033[33mIngrese un número: \033[0m")

        # Intentos fallidos del usuario
        while(nroIngresado != nroAleatorio and IntentosRestantes > 1):
            
            IntentosRestantes = IntentosRestantes - 1

            if(nroIngresado > nroAleatorio):
                print("El número secreto es menor al ingresado.\n")
                print(f"Te quedan {IntentosRestantes} intentos.")

            elif (nroIngresado < nroAleatorio):
                print("El número secreto es mayor al ingresado.\n")
                print(f"Te quedan {IntentosRestantes} intentos.")


            # Petición y Validación de Tipo de dato ingresado
            nroIngresado = input("\033[33mIngrese un número: \033[0m")
            valido = 0
            while (valido == 0):
                try:
                    nroIngresado = int(nroIngresado)
                    valido = 1
                except ValueError:
                    print(f"Intente nuevamente.")
                    nroIngresado = input("\033[33mIngrese un número: \033[0m")
                        
            # Validación por rango
            while(nroIngresado < 1 or nroIngresado > 100):
                print("El número ingresado debe estar entre 1 y 100.")
                print("\033[33mIngrese otro número:\033[0m")
                nroIngresado = int(input())
            

        # Fín del juego        
        archivoJugador.seek(posicion, 0)
        jugador = pickle.load(archivoJugador)

        if(nroIngresado == nroAleatorio):
            jugador.Juegos[0][1] += 1            
            finDeJuego = 1
            jugador.Creditos += Apuesta 
            print("\n\033[32m¡Ganaste!\033[0m El número secreto era:", nroAleatorio)
            print(f"\033[32m¡Has ganado ${Apuesta}!\033[0m")
        else:            
            jugador.Juegos[1][1] += 1
            finDeJuego = 1
            print("\n\033[31m¡Perdiste!\033[0m El número secreto era:", nroAleatorio)
            jugador.Creditos -= Apuesta
            print(f"\n\033[31mHas perdido ${Apuesta}.\033[0m")

        modificarJugador(posicion, jugador.Creditos, jugador.Juegos)

        # Volver a jugar o salir
        print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m
A - Seguir jugando
B - Salir a menú principal
""")
        opcionmenujuego = input("\033[33mSeleccione una opción: \033[0m").lower()

        # Validación de opciones
        while(opcionmenujuego<"a" or opcionmenujuego>"b"):
            print("Ingrese una opción válida.")
            print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m
A - Seguir jugando
B - Salir a menú principal
""")
            opcionmenujuego = input("\033[33mSeleccione una opción: \033[0m").lower()

        if (opcionmenujuego == 'a'):
            IntentosRestantes = 6
            nroAleatorio = random.randint(1,100)
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            finDeJuego = 1

# ######################## C - BLACK JACK ########################

def valorCarta(carta):
    valor = carta % 100
    if(valor>=10):
        valor = 10 
    if(valor == 1):
        valor = 11 
    return valor

def nombreCarta(carta):
    palos = ["diamantes","picas","corazones", "tréboles"] 
    valor = carta % 100 
    palo = carta // 100
    nombrePalo = palos[palo-1]
    if (valor == 1):
        nombreCarta = "As de "+nombrePalo
        return nombreCarta
    if (valor == 11):
        nombreCarta = "J de "+nombrePalo
        return nombreCarta
    if (valor == 12):
        nombreCarta = "Q de "+nombrePalo
        return nombreCarta
    if (valor == 13):
        nombreCarta = "K de "+nombrePalo
        return nombreCarta
    if (valor <=10 and valor>=2):
        nombreCarta = str(valor)+" de "+nombrePalo
        return nombreCarta
    
def JuegoBlackJack():
    os.system('cls' if os.name == 'nt' else 'clear')
    global nombresUsuariosBlackjack
    global cantidadGanadasBlackjack

    #Inicializa variables de juego
    finDeJuego = 0
    rondaTerminada = 0

    mazo = [101,102,103,104,105,106,107,108,109,110,111,112,113,
                201,202,203,204,205,206,207,208,209,210,211,212,213,
                301,302,303,304,305,306,307,308,309,310,311,312,313,
                401,402,403,404,405,406,407,408,409,410,411,412,413]
    
    mazoMezclado = random.sample(mazo,51)

    #mazoMezclado = [106,106,106,106,101,201,301,401]
    
    manoJugador = 0
    asesJugador = 0
    manoCrupier = 0
    asesCrupier = 0


    # Menú del juego y nombre usuario       
    InicioBlackJack()    
    nombreUsuario = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()
        
    # Validación de existencia de usuario 
    posicion = busquedaDicoJugador(nombreUsuario)

    if posicion != -1:
        # User existente
        print(f"\033[32m Bienvenido nuevamente {nombreUsuario}!")

    else:
        print(f"\033[32m Bienvenido {nombreUsuario}!")
        altaJugador(nombreUsuario)
        posicion = busquedaDicoJugador(nombreUsuario)      
          
    input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")

    archivoJugador.seek(posicion, 0)
    jugador = pickle.load(archivoJugador)
    creditos = jugador.Creditos
    tamRegistroJugador = archivoJugador.tell()
    tamArchivoJugador = os.path.getsize(URL_JUGADORES)
    cantRegistrosJugadores = tamArchivoJugador // tamRegistroJugador

    if(finDeJuego == 0):
        print(f"""
BIENVENIDO \033[32m{nombreUsuario}\033[0m!
A - Iniciar juego
B - Ver reglas
C - Volver al menu
""")
    
        opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
        while(opcionmenujuego!="a" and opcionmenujuego!="b" and opcionmenujuego!="c"):
            print("Ingrese una opción válida.")
            opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
    
        # Opciones del menú del juego
        if (opcionmenujuego == 'a'):
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            ReglasBlackJack()
            finDeJuego = 0
        else:
            finDeJuego = 1
    
    

    while (finDeJuego == 0):

        os.system('cls' if os.name == 'nt' else 'clear')
        #Validación de apuesta
        Apuesta = validacionApuesta(creditos)  
        while Apuesta > creditos:
            print(f"\n\033[31m¡Error!\033[0m No puedes apostar más de lo que tienes. Tus créditos son: ${creditos}.")
            Apuesta = validacionApuesta(creditos)

        os.system('cls' if os.name == 'nt' else 'clear')
        
        #Contador de mazo
        i=0
        rondaTerminada = 0

        #Muestra y calcula mano Jugador 
        print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m 
Tu mano es:
""")
        print(nombreCarta(mazoMezclado[i]))
        manoJugador = manoJugador + valorCarta(mazoMezclado[i])
        if(valorCarta(mazoMezclado[i]) == 11):
            asesJugador = asesJugador+1
        i=i+2
        print(nombreCarta(mazoMezclado[i]))
        manoJugador = manoJugador + valorCarta(mazoMezclado[i])
        if(valorCarta(mazoMezclado[i]) == 11):
            asesJugador = asesJugador+1
        i=i-1
        if(manoJugador > 21):
            manoJugador = manoJugador-10
            asesJugador = asesJugador-1     
        print("Tu mano tiene un valor acumulado de: "+ str(manoJugador))    

        #Muestra y calcula mano Crupier 
        print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m 
La mano del Crupier es:
""")
        print(nombreCarta(mazoMezclado[i]))
        manoCrupier = manoCrupier + valorCarta(mazoMezclado[i])
        if(valorCarta(mazoMezclado[i]) == 11):
            asesCrupier = asesCrupier+1
        i=i+2
        print(nombreCarta(mazoMezclado[i]))
        manoCrupier = manoCrupier + valorCarta(mazoMezclado[i])
        if(valorCarta(mazoMezclado[i]) == 11):
            asesCrupier = asesCrupier+1
        i=i+1
        if(manoCrupier > 21):
            manoCrupier = manoCrupier-10
            asesCrupier = asesCrupier-1  
        print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))    
            
        

        print("\033[33m\n¿Quieres pedir otra carta o plantarte?\033[0m ")
        respuesta = input()

        # Verificación de respuesta (pedir, plantarse o salir)
        while (respuesta != 'pedir' and respuesta != 'plantarse'):
            print("""\n
Respuesta incorrecta. Intente nuevamente.
* Recuerda que solo se permite introducir 'pedir' o 'plantarse' (Para salir coloque 'salir').
""")
            respuesta = input("\033[33mRespuesta: \033[0m")
        while(respuesta != "plantarse" and rondaTerminada == 0):
            print(f"\nSalio la carta: {nombreCarta(mazoMezclado[i])}")
            manoJugador = manoJugador + valorCarta(mazoMezclado[i])
            if(valorCarta(mazoMezclado[i]) == 11):
                asesJugador = asesJugador+1
            i=i+1
            
            if(manoJugador > 21 and asesJugador == 0):
                print("\nTu mano tiene un valor acumulado de: "+ str(manoJugador))   
                print("\033[31m\nPerdiste. \033[0mTu mano superó los 21.")
                jugador.Juegos[1][2] += 1
                jugador.Creditos -= Apuesta
                rondaTerminada = 1
            else:
                if(manoJugador > 21):

                    manoJugador = manoJugador-10
                    asesJugador = asesJugador-1

            if(rondaTerminada == 0):
                print("\nTu mano tiene un valor acumulado de: "+ str(manoJugador))   
                print("\033[33m¿Quieres Pedir otra carta o Plantarte?\033[0m")
                respuesta = input()

                #Verificación de respuesta (pedir, plantarse o salir)
                while (respuesta != 'pedir' and respuesta != 'plantarse' and respuesta != 'salir'):
                    print("""\n
Respuesta incorrecta. Intente nuevamente.
Recuerda que solo se permite introducir 'pedir' o 'plantarse' (Para salir coloque 'salir').
     """)       
                    respuesta = input("\033[33mRespuesta: \033[0m")

        while(manoCrupier<=16 and rondaTerminada == 0):
            print("\n El crupier pide otra carta: ")
            print(f"Salio la carta: {nombreCarta(mazoMezclado[i])}")
            manoCrupier = manoCrupier + valorCarta(mazoMezclado[i])

            if(valorCarta(mazoMezclado[i]) == 11):
                asesCrupier = asesCrupier+1
            i=i+1

            if(manoCrupier > 21 and asesCrupier == 0):
                print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))    
                print("\033[32m\n¡Ganaste! \033[0mLa mano del crupier superó los 21.")
                jugador.Juegos[0][2] += 1    
                jugador.Creditos += Apuesta             
                rondaTerminada = 1     

            else:
                if(manoCrupier > 21):
                    manoCrupier = manoCrupier-10
                    asesCrupier = asesCrupier-1                       
                print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))                                       

        if(rondaTerminada == 0):             
            if(manoJugador>manoCrupier):
                print(f"\nTu mano tiene un valor acumulado de: {manoJugador}, y la del crupier: {manoCrupier}")
                print("\033[32mGanaste")
                jugador.Juegos[0][2] += 1  
                jugador.Creditos += Apuesta
            elif(manoJugador<manoCrupier):
                print(f"\nTu mano tiene un valor acumulado de: {manoJugador}, y la del crupier: {manoCrupier}")
                print("\033[31mPerdiste")
                jugador.Juegos[1][2] += 1  
                jugador.Creditos -= Apuesta
            else:
                print(f"\nTu mano tiene un valor acumulado de: {manoJugador}, y la del crupier: {manoCrupier}")
                print("\033[33mEmpataron")

            
        modificarJugador(posicion, jugador.Creditos, jugador.Juegos)
                    
                        
        print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m
A - Seguir jugando
B - Salir a menú principal
""")
        opcionmenujuego = input("\033[33mSeleccione una opción: \033[0m").lower()
        while(opcionmenujuego<"a" or opcionmenujuego>"b"):
            print("Ingrese una opción válida.")
            opcionmenujuego = input("\033[33mSeleccione una opción: \033[0m").lower()
        
        if (opcionmenujuego == 'a'):
            mazoMezclado = random.sample(mazo,k=mi_Len(mazo))               
            manoJugador = 0
            asesJugador = 0
            manoCrupier = 0
            asesCrupier = 0
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            finDeJuego = 1
        
######################## D - Par o impar ########################

def JuegoParOImpar():

    finDeJuego = 0

    # Menú del juego y nombre usuario
    InicioParOImpar()
    nombreUsuario = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()
    posicion = busquedaDicoJugador(nombreUsuario)
    
    # Validación de existencia y cantidad de users
    if posicion != -1:
        # User existente
        print(f"\033[32m Bienvenido nuevamente {nombreUsuario}!")
    
    else:
        print(f"\033[32m Bienvenido {nombreUsuario}!")
        altaJugador(nombreUsuario)
        posicion = busquedaDicoJugador(nombreUsuario)

    input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")                            

    archivoJugador.seek(posicion, 0)
    jugador = pickle.load(archivoJugador)
    creditos = jugador.Creditos

    if (creditos == 0.0):    
        print(f"\n\033[31m¡Error!\033[0m No tienes créditos para apostar.")
        input("Presiona enter para volver al menú principal.")
        finDeJuego = 1

    os.system('cls' if os.name == 'nt' else 'clear')
    if(finDeJuego == 0):
        print(f"""
    A - Iniciar juego
    B - Ver reglas
    C - Volver al menu
    """)
            
        opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()
        while(opcionmenujuego!="a" and opcionmenujuego!="b" and opcionmenujuego!="c"):

            print("Ingrese una opción válida.")
            opcionmenujuego = input("\033[33m Seleccione una opción: \033[0m ").lower()

        # Opciones del menú del juego
        if (opcionmenujuego == 'a'):
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            ReglasParOImpar()
            finDeJuego = 0
        else:
            finDeJuego = 1

    while (finDeJuego == 0 and creditos > 0.0):
        dadoA = random.randint(1, 6)
        dadoB = random.randint(1, 6)
        suma = dadoA + dadoB

        #Validación de apuesta
        Apuesta = validacionApuesta(creditos)  
        while Apuesta > creditos:
            print(f"\n\033[31m¡Error!\033[0m No puedes apostar más de lo que tienes. Tus créditos son: ${creditos}.")
            Apuesta = validacionApuesta(creditos)


        # Input
        print("""
\033[33m\n|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\n\033[0m 
Los dados se hán tirado.
Crees que la suma será \033[33mpar o impar\033[0m?\n
        """)
        respuesta = input("\033[33mRespuesta: \033[0m").lower()

        # Verificación de respuesta (par, impar o salir)
        while (respuesta != 'par' and respuesta != 'impar' and respuesta != 'salir'):
            print("""\n
Respuesta incorrecta. Intente nuevamente.
* Recuerda que solo se permite introducir 'par' o 'impar'(Para salir coloque 'salir').
            """)
            respuesta = input("\033[33mRespuesta: \033[0m").lower()
    
        # Comparación de respuesta del usuario y los dados
        if (suma % 2 == 0 and respuesta == 'par' or suma % 2 != 0 and respuesta == 'impar'):
            jugador.Juegos[0][3] += 1               
            
            print(f"\n\033[32m¡Acertaste!\033[0m Los números fueron {dadoA} y {dadoB}, y suman {suma}.")
            print(f"Tu ganancia fué de: ${Apuesta}.")
            creditos += Apuesta
            print(f"Tus créditos restantes són ${creditos}.")

            if (creditos > 0.0):
                # Apostar nuevamente luego de jugar
                print(f"Quiere volver a apostar? (s o n)")
                seguirApostando = input()
                while(seguirApostando != 's' and seguirApostando != 'n'):
                    print(f"Quiere volver a apostar?(s o n)")
                    seguirApostando = input()
                if (seguirApostando == 'n'):
                    finDeJuego = 1
            else:
                print("Te has quedado sín créditos para apostar. Gracias por jugar!")
                input("Presiona enter para volver al menú principal.")
                finDeJuego = 1

        elif (respuesta == 'salir'):
            finDeJuego = 1
        else:            
            creditos -= Apuesta
            jugador.Juegos[1][3] += 1    

            print(f"\n\033[31m¡Te equivocaste!\033[0m Los números fueron {dadoA} y {dadoB}, y suman {suma}.")
            print(f"Tu pérdida fué de: ${Apuesta}.")
            print(f"Tus créditos són ${creditos}.")

            if (creditos > 0.0):
                # Apostar nuevamente luego de jugar
                print(f"Quiere volver a apostar?(s o n)")
                seguirApostando = input()
                while(seguirApostando != 's' and seguirApostando != 'n'):
                    print(f"Quiere volver a apostar?(s o n)")
                    seguirApostando = input()
                if (seguirApostando == 'n'):
                    finDeJuego = 1
            else:
                finDeJuego = 1

    if (creditos <= 0.0):
        print("Te has quedado sín créditos para apostar. Gracias por jugar!")
        input("Presiona enter para volver al menú principal.")

    print(f"\n\033[32m MODIFICACION HECHA!\033[0m")
    modificarJugador(posicion, creditos, jugador.Juegos)
    

####################### REPORTES ########################

def reporteListaJugadores():

    global URL_JUGADORES
    global archivoJugador

    print("####################################################################")
    ordenarArchivoJugadorCreditos()
    
    j = Jugador()
    archivoJugador.seek(0,0)

    print("Nombre:\t\t\tCreditos disponibles:")

    while archivoJugador.tell() < os.path.getsize(URL_JUGADORES):
        j = pickle.load(archivoJugador)
        print(j.Nombre, j.Creditos,)
    input()
    ordenarArchivoJugador()
    
def reporteJuegosJugadosPorJugador():
    global URL_JUGADORES
    global archivoJugador

    inputNombre = input("\033[33mIngrese el nombre del jugador a buscar: \033[0m").capitalize()

    pos = busquedaDicoJugador(inputNombre)
    if pos == -1:
        print(f"\033[31mEl jugador {inputNombre} no existe en el registro.\033[0m")
    else:
        archivoJugador.seek(pos, 0)
        j = pickle.load(archivoJugador)
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m \tJugador \033[32m{inputNombre}\033[0m \t Creditos disponibles: \033[32m{j.Creditos}\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m Juegos jugados \t\tPartidas ganadas \tPartidas perdidas \033[32m #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m Mayor y Menor:  \t\t\t\033[32m{j.Juegos[0][0]}\033[0m \t\t\t\033[31m{j.Juegos[1][0]}\033[0m \033[32m\t   #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m Número Secreto: \t\t\t\033[32m{j.Juegos[0][1]}\033[0m \t\t\t\033[31m{j.Juegos[1][1]}\033[0m \033[32m\t   #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m Blackjack:      \t\t\t\033[32m{j.Juegos[0][2]}\033[0m \t\t\t\033[31m{j.Juegos[1][2]}\033[0m \033[32m\t   #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#\033[0m Par o Impar:    \t\t\t\033[32m{j.Juegos[0][3]}\033[0m \t\t\t\033[31m{j.Juegos[1][3]}\033[0m \033[32m\t   #|#|\033[0m")
        print(f"\033[32m|#|#\t\t\t\t\t\t\t\t\t   #|#|\033[0m")
        print(f"\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m")
    input("\033[33m\nPresiona enter para volver al menú Reportes \033[0m")     
        
def Reportes():
    
    opc = ""

    while (opc!="s"):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f""" \033[32m
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
|#|#                                                             #|#|
|#|#                           REPORTES                          #|#|
|#|#                                                             #|#|
\033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m\n
    A - Lista de jugadores, ordenados por créditos disponibles
    B - Juegos juegados por un jugador
    S - Salir a menú principal
""")
        opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()
    
   
       # Validación de opción de usuario
        while (opc<"a" or opc>"b" and opc!= "s"):
            opc = input("\033[33m    Opción inválida. Intente nuevamente:  \033[0m").lower()
        match opc:
            case "a": reporteListaJugadores()
            case "b": reporteJuegosJugadosPorJugador()                        


####################### ADMINISTRACION ########################

def Administracion():
    contraseña = "admin123"
    contraseñaIngresada = ""
    intentos = 3
    
    os.system('cls' if os.name == 'nt' else 'clear')
    while contraseña != contraseñaIngresada and intentos > 0:
        getpass = __import__('getpass')
        
        contraseñaIngresada = getpass.getpass("\n\033[32mIngrese la contraseña de administrador para acceder a esta sección: \033[0m")

        if contraseñaIngresada == contraseña:
            print("\033[32m\nAcceso concedido. Bienvenido al menú de administración.\033[0m")
            input("\033[33m\nPresiona enter para continuar \033[0m")

            
            opc = ""
            
            while (opc!="3"):
                menuAdministracion()

                opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()
                match opc:
                    case "1": AdministracionCategorias()
                    case "2": AdministracionOpciones()
                    case "3": print("3")
                    

        else:
            print("\033[31mContraseña incorrecta.\033[0m")
            intentos -= 1

    if intentos == 0:
        print("\033[31mSuperó los 3 intentos de ingresar contraseña, salga e intente nuevamente”\033[0m")
        input("\033[33m\nPresiona enter para volver al menú principal \033[0m")

def AdministracionCategorias():

    opc = ""

    while (opc != "4"):
        os.system('cls' if os.name == 'nt' else 'clear')
        menuAdministracionCategorias()

        opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()
        match opc:
            case "1": altaCategoria()
            case "2": modificarCategoria()
            case "3": bajaCategoria()
            
def AdministracionOpciones():

    opc = ""

    while (opc != "3"):
        os.system('cls' if os.name == 'nt' else 'clear')
        menuAdministracionOpciones()

        opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()
        match opc:
            case "1": altaOpciones()
            case "2": consultaOpciones()

 
####################### TESTING ########################

def Testing():
    # global archivoJugador
    #altaJugador("Fran")
    #altaJugador("Mbappe")
    # mostrarJugadores()
    # pf = busquedaDicoJugador("mbappe")
    # print("pm: ", pf)
    # # nnn = input("ingrese nombre")
    # # pos = busquedaDicoJugador(nnn)
    
    # # if(pos == -1):
    # #     print("no existe")
    # #     altaJugador(nnn)
    # # else:
        
    # #     archivoJugador.seek(pos,0)
    # #     j = pickle.load(archivoJugador)
    # #     m = j.Juegos
    # #     print(m)
    # #     modificarJugador(pos, 10, m)  # Ejemplo de modificación
    # #     print("existe")

    # archivoJugador.seek(pf,0)
    # j = pickle.load(archivoJugador)
    # m = j.Juegos
    # print(m)
    # m[3][0]=3
    # modificarJugador(pf, float(100000), m)  # Ejemplo de modificación
    # mostrarJugadores() 

    #mostrarJugadores()    

    #mostrarCategorias()
    #altaCategoria()
    #mostrarCategorias()
    #modificarCategoria()
    #bajaCategoria()

    #altaOpciones()
    #consultaOpciones()
    #mostrarOpciones(1)

    input("Enter")
    

######################## FUNCIÓN MAIN ########################

opc = "" # así lo obligo a entrar al mientras y lo convierto en un Repetir
mostrar_menu = 0

abrirArchivos()


while (opc!="s"):
    if(mostrar_menu == 0):
        advertenciaDeUso()
        input("\033[33m    Presione Enter para continuar \033[0m")
        mostrar_menu = 1

    MenuGeneral()
    
    opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()


    # Validación de opción de usuario
    while (opc<"a" or opc>"g" and opc!= "s"):
        
        MenuGeneral()
        opc = input("\033[33m    Opción inválida. Intente nuevamente:  \033[0m").lower()
    
    match opc:
        case "a": JuegoMayorMenor()
        case "b": JuegoNumeroSecreto()
        case "c": JuegoBlackJack()
        case "d": JuegoParOImpar()
        case "e": Reportes()
        case "f": Administracion()
        case "g": Testing()
        case "s": salir()
    if (opc != 's'):
        opc = ''

            