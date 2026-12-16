######################## INTEGRANTES ########################
# Tomas Godoy
# David Treccarichi
# Francisco Grandin
# Joaquin Insaurralde
#############################################################
import random
import os


######################## Variables de Puntajes Globales ########################

nombresUsuariosMayorMenor = []
puntajesMayorMenor = []
creditosMayorMenor = []

nombresUsuariosNumeroSecreto = []
cantidadJugadasNumeroSecreto = []
cantidadGanadasNumeroSecreto = []
cantidadPerdidasNumeroSecreto = []

nombresUsuariosBlackjack = []
cantidadGanadasBlackjack = []

nombresUsuariosParOImpar = []
cantidadJugadasParOImpar = []
cantidadGanadasParOImpar = []
creditosParOImpar = []

# ######################## Menús #####################################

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
|#|#|    \033[37m S - Salir del programa                                        \033[32m            |#|#|
|#|#|                                                                               |#|#|
|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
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
    print("blackjack")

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

 
####################### Validaciones ########################
def validacionNombre (nombreUsuarios):
   
   if (len(nombreUsuarios) > 9):
       print("No hay espacio para mas jugadores.")
       print("Una vez ")
    
def validacionApuesta (creditos):
    valido = 0
    while (valido == 0):
        try:
            apuesta = float(input(f"Ingrese el dinero a apostar. Recuerde no puede ser mayor a ${creditos}"))
            valido = 1
        except ValueError:
            print(f"Intente nuevamente.")
    return apuesta

######################## JUEGOS ########################

######################## A - Mayor a menor ########################
def JuegoMayorMenor():
    global nombresUsuariosMayorMenor
    global puntajesMayorMenor
    global creditosMayorMenor

    puntaje = 0
    finDeJuego = 1
    
    # Menú del juego y nombre usuario
    InicioMayorMenor()
    nombreMayorMenor = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()

    # Validación de existencia y cantidad de users
    if nombreMayorMenor in nombresUsuariosMayorMenor:

        # User existente
        print(f"\033[32m Bienvenido nuevamente {nombreMayorMenor}!")
        indice = nombresUsuariosMayorMenor.index(nombreMayorMenor)
        print(f"Dispones de ${creditosMayorMenor[indice]} en créditos.")

        #Restricción créditos        
        if (creditosMayorMenor[indice] <= 0.0):
            print("No posee créditos para jugar.")
            input("\033[33m Presiona Enter para salir. \033[0m \n")
            finDeJuego = 1
        else:
            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")
            finDeJuego = 0

    else:
        # Nuevo user
        if (len(nombresUsuariosMayorMenor) <= 9):
            #Inicializa variables de juego
            creditos = 1000
            finDeJuego = 0
            print(f"\033[32m Bienvenido {nombreMayorMenor}!")
            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")

            #Realiza entradas en variables globales
            nombresUsuariosMayorMenor.append(nombreMayorMenor)
            puntajesMayorMenor.append(puntaje)
            creditosMayorMenor.append(creditos)
            indice = nombresUsuariosMayorMenor.index(nombreMayorMenor)            
        else:
            #Cupo lleno
            print("No hay cupo para nuevos usuarios. Intente en otro momento.")
            input("\033[33m Presiona Enter para volver al menú principal. \033[0m \n")
            finDeJuego = 1
    
    

    # Comienzo del juego
    while(finDeJuego == 0):                        
        os.system('cls' if os.name == 'nt' else 'clear')

        print("    Comencemos:")

        #Validación de apuesta
        Apuesta = validacionApuesta(creditosMayorMenor[indice])              
            
        #Inicializa numeros aleatorios        
        nroAleatorio = random.randint(1,1000)
        nroAleatorioParaaAdivinar = random.randint(1,1000)
        print("\n    Salió el número \033[32m",nroAleatorio)

        eleccion = input("\033[0m\n    ¿El siguiente número es\033[33m mayor o menor\033[0m?(Para volver, coloque \033[33msalir\033[0m)").lower()

        # Verificación para que coloque solo 'mayor' y 'menor'
        while(eleccion != "mayor" and eleccion != "menor" and eleccion != "salir"):
            eleccion = input("Opcion incorrecta, coloque \033[33m'mayor' o 'menor'\033[0m?(Para volver, coloque \033salir\033): ").lower()
        
        # Verificación de asertividad en la respuesta del usuario
        if((eleccion == "mayor" and nroAleatorio < nroAleatorioParaaAdivinar) or (eleccion == "menor" and nroAleatorio > nroAleatorioParaaAdivinar)):
            puntaje += 1
            nroAleatorio = nroAleatorioParaaAdivinar
            nroAleatorioParaaAdivinar = random.randint(1,1000)
            
            print("\n    ¡Adivinaste!\n")
            print(f"Ganaste {Apuesta*2} créditos!")
            creditosMayorMenor[indice] += Apuesta
            print(f"Su saldo actual es de: ${creditosMayorMenor[indice]}")

            # Apostar nuevamente luego de jugar
            print(f"¿Quiere volver a apostar? (s o n)")
            seguirApostando = input()
            while(seguirApostando != 's' and seguirApostando != 'n'):
                print(f"Ingrese una opción valida (s o n)")
                seguirApostando = input()
            if (seguirApostando == 'n'):
                finDeJuego = 1

        # Salir          
        elif(eleccion == "salir"):
            finDeJuego = 1
            
        # Perdió el usuario
        else:
            print(f"\n\n    El número era: {nroAleatorioParaaAdivinar}")
            print(f"    Jugador: {nombresUsuariosMayorMenor[indice]}")
            print(f"Perdiste {Apuesta} créditos!")
            creditosMayorMenor[indice] -= Apuesta
            print(f"Su saldo actual es de: ${creditosMayorMenor[indice]}")
            print(f"    Tu puntaje hasta aquí fué: {puntaje}")
            

            # Verificación para mostrar racha mas alta != 0 si hizo n puntos y no tenía puntaje
            if (puntajesMayorMenor[indice] > 0):
                print(f"    Su racha más alta: {puntajesMayorMenor[indice]}")
            else:
                print(f"    Su racha más alta: {puntaje}")

            # Si es mejor que el almacenado, se superpone el mejor puntaje
            if(puntajesMayorMenor[indice] < puntaje):
                print(f"""
\n    \033[32m¡FELICITACIONES!                 
    Superaste tu marca personal anterior, se ha actualizado tu puntaje máximo.\033[0m \n
""")
                print(f"Su racha fué de {puntaje} aciertos.")
                puntajesMayorMenor[indice] = puntaje

            # Comenzar a jugar nuevamente
            if (creditosMayorMenor[indice] <= 0.0):
                print("No posee créditos para seguir jugando.")
                input("\033[33m Presiona Enter para salir. \033[0m \n")
                finDeJuego = 1

            else:
                input("\033[33m    Presiona Enter para comenzar a jugar. \033[0m \n")
                puntaje = 0

        # Evitar igualdad en la aleatoriedad del número nuevo y el anterior
        while(nroAleatorioParaaAdivinar == nroAleatorio):
            nroAleatorioParaaAdivinar = random.randint(1,1000)


######################## B - Número secreto ########################

def ValidacionNumeroSecreto(nroIngresado):
    while(nroIngresado < 1 or nroIngresado > 100):
        print("El número ingresado debe estar entre 1 y 100.")
        print("Ingrese otro número:")
        nroIngresado = int(input())
    
def JuegoNumeroSecreto():
    global nombresUsuariosNumeroSecreto
    global cantidadJugadasNumeroSecreto
    global cantidadGanadasNumeroSecreto
    global cantidadPerdidasNumeroSecreto

    # Var para nuevo jugador
    jugadas = 0
    # Var para jugador antiguo
    indexUsuarioNumeroSecreto = 0

    IntentosRestantes = 6
    nroAleatorio = random.randint(1,100)
    finDeJuego= 1
    
    # Menú del juego y nombre usuario       
    InicioNumeroSecreto()
    nombreNumeroSecreto = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()

    # Validación de existencia y cantidad de users
    if nombreNumeroSecreto in nombresUsuariosNumeroSecreto:
        # User existente
        print(f"Bienvenido nuevamente {nombreNumeroSecreto}!")
        input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")
        indexUsuarioNumeroSecreto = nombresUsuariosNumeroSecreto.index(nombreNumeroSecreto)
        finDeJuego = 0
    else:
        # Nuevo user
        if (len(nombresUsuariosNumeroSecreto) <= 9):
            print(f"Bienvenido {nombreNumeroSecreto}!")
            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")
            nombresUsuariosNumeroSecreto.append(nombreNumeroSecreto)
            cantidadJugadasNumeroSecreto.append(jugadas)
            cantidadGanadasNumeroSecreto.append(jugadas)
            cantidadPerdidasNumeroSecreto.append(jugadas)
            finDeJuego = 0
        else:
        # Cupo lleno
            print("No hay cupo para nuevos usuarios. Intente en otro momento.")
            input("\033[33m Presiona Enter para volver al menú principal. \033[0m \n")
            finDeJuego = 1


    while(finDeJuego == 0):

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
        if(nroIngresado == nroAleatorio):
            cantidadJugadasNumeroSecreto[indexUsuarioNumeroSecreto] += 1
            cantidadGanadasNumeroSecreto[indexUsuarioNumeroSecreto] += 1
            finDeJuego = 1
            print("\n\033[32m¡Ganaste!\033[0m El número secreto era:", nroAleatorio)
        else:
            cantidadJugadasNumeroSecreto[indexUsuarioNumeroSecreto] += 1
            cantidadPerdidasNumeroSecreto[indexUsuarioNumeroSecreto] += 1
            finDeJuego = 1
            print("\n\033[31m¡Perdiste!\033[0m El número secreto era:", nroAleatorio)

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
    
    mazoMezclado = random.sample(mazo,k=len(mazo))

    #mazoMezclado = [106,106,106,106,101,201,301,401]
    
    manoJugador = 0
    asesJugador = 0
    manoCrupier = 0
    asesCrupier = 0


    # Menú del juego y nombre usuario       
    InicioBlackJack()    
    nombreUsuarioBlackJack = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()
        
    # Validación de existencia y cantidad de users
    if nombreUsuarioBlackJack in nombresUsuariosBlackjack:
        # User existente
        print(f"\033[33m Bienvenido nuevamente {nombreUsuarioBlackJack}!")                          
        input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")       
    
    else:
        # Nuevo user
        if (len(nombresUsuariosBlackjack) <= 9):
            print(f"Bienvenido {nombreUsuarioBlackJack}!")
    
            #Realiza entradas en variables globales
            nombresUsuariosBlackjack.append(nombreUsuarioBlackJack)
            cantidadGanadasBlackjack.append(0)                

            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")
            
        else:
            # Cupo lleno
            print("No hay cupo para nuevos usuarios. Intente en otro momento.")
            input("\033[33m Presiona Enter para volver al menú principal. \033[0m \n")
            finDeJuego = 1    
    
    print(f"""
BIENVENIDO \033[32m{nombreUsuarioBlackJack}\033[0m!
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
    
    

    while (finDeJuego == 0):
        indice = nombresUsuariosBlackjack.index(nombreUsuarioBlackJack)
        #Contador de mazo
        i=0
        rondaTerminada = 0

        #Muestra y calcula mano Jugador 
        print("Tu mano es: ")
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
        print("Tu mano tiene un valor acumulado de: "+ str(manoJugador))    

        #Muestra y calcula mano Crupier 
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
        print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))    
            
        

        print("¿Quieres pedir otra carta o plantarte?")
        respuesta = input()

        # Verificación de respuesta (pedir, plantarse o salir)
        while (respuesta != 'pedir' and respuesta != 'plantarse' and respuesta != 'salir'):
            print("""\n
Respuesta incorrecta. Intente nuevamente.
* Recuerda que solo se permite introducir 'pedir' o 'plantarse' (Para salir coloque 'salir').
""")
            respuesta = input("\033[33mRespuesta: \033[0m").lower()

        while(respuesta != "plantarse" and rondaTerminada == 0):
            print(nombreCarta(mazoMezclado[i]))
            manoJugador = manoJugador + valorCarta(mazoMezclado[i])
            if(valorCarta(mazoMezclado[i]) == 11):
                asesJugador = asesJugador+1
            i=i+1
            
            if(manoJugador > 21 and asesJugador == 0):
                print("Tu mano tiene un valor acumulado de: "+ str(manoJugador))   
                print("Perdiste. Tu mano superó los 21.")
                rondaTerminada = 1
            else:
                if(manoJugador > 21):

                    manoJugador = manoJugador-10
                    asesJugador = asesJugador-1

                print("Tu mano tiene un valor acumulado de: "+ str(manoJugador))   
                print("¿Quieres Pedir otra carta o Plantarte?")
                respuesta = input()
                # Verificación de respuesta (pedir, plantarse o salir)
                while (respuesta != 'pedir' and respuesta != 'plantarse' and respuesta != 'salir'):
                    print("""\n
                    Respuesta incorrecta. Intente nuevamente.
                    * Recuerda que solo se permite introducir 'pedir' o 'plantarse' (Para salir coloque 'salir').
                    """)

        while(manoCrupier<=16 and rondaTerminada == 0):
            print(nombreCarta(mazoMezclado[i]))
            manoCrupier = manoCrupier + valorCarta(mazoMezclado[i])
            if(valorCarta(mazoMezclado[i]) == 11):
                asesCrupier = asesCrupier+1
            i=i+1
            if(manoCrupier > 21 and asesCrupier == 0):
                print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))    
                print("¡Ganaste! La mano del crupier superó los 21.")
                cantidadGanadasBlackjack[indice] += 1
                rondaTerminada = 1                    
            else:
                if(manoCrupier > 21):
                    manoCrupier = manoCrupier-10
                    asesCrupier = asesCrupier-1                       
                print("La mano del Crupier tiene un valor acumulado de: "+ str(manoCrupier))                                       

        if(rondaTerminada == 0):             
            if(manoJugador>manoCrupier):
                print("Ganaste")
                cantidadGanadasBlackjack[indice] += 1
            elif(manoJugador<manoCrupier):
                print("Perdiste")
            else:
                print("empate")

            

                    
                        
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
            mazoMezclado = random.sample(mazo,k=len(mazo))               
            manoJugador = 0
            asesJugador = 0
            manoCrupier = 0
            asesCrupier = 0
            finDeJuego= 0
        elif(opcionmenujuego == 'b'):
            finDeJuego = 1

        

######################## D - Par o impar ########################

def JuegoParOImpar():
    global nombresUsuariosParOImpar
    global cantidadJugadasParOImpar
    global cantidadGanadasParOImpar
    global creditosParOImpar

    finDeJuego = 1
    puntajeInicial = 0

    # Menú del juego y nombre usuario
    InicioParOImpar()
    nombreParOImpar = input("\033[33m Ingrese su nombre: \033[0m ").capitalize()
    
    # Validación de existencia y cantidad de users
    if nombreParOImpar in nombresUsuariosParOImpar:
        # User existente
        print(f"\033[33m Bienvenido nuevamente {nombreParOImpar}!")
        indice = nombresUsuariosParOImpar.index(nombreParOImpar)
        print(f"Dispones de ${creditosParOImpar[indice]} en créditos.")
    
        #Restricción créditos        
        if (creditosParOImpar[indice] <= 0.0):
            print("No posee créditos para jugar.")
            input("\033[33m Presiona Enter para salir. \033[0m \n")
            finDeJuego = 1
        else:
            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")
            finDeJuego = 0    

    else:
        # Nuevo user
        if (len(nombresUsuariosParOImpar) <= 9):
            creditos = 1000
            print(f"Bienvenido {nombreParOImpar}!")
            input("\033[33m Presiona Enter para comenzar a jugar. \033[0m \n")

            #Realiza entradas en variables globales
            nombresUsuariosParOImpar.append(nombreParOImpar)
            cantidadJugadasParOImpar.append(puntajeInicial)
            cantidadGanadasParOImpar.append(puntajeInicial)
            creditosParOImpar.append(creditos)
            
            indice = nombresUsuariosParOImpar.index(nombreParOImpar)
            finDeJuego = 0
        else:
        # Cupo lleno
            print("No hay cupo para nuevos usuarios. Intente en otro momento.")
            input("\033[33m Presiona Enter para volver al menú principal. \033[0m \n")
            finDeJuego = 1


    os.system('cls' if os.name == 'nt' else 'clear')

    while (finDeJuego == 0):
        dadoA = random.randint(1, 6)
        dadoB = random.randint(1, 6)
        suma = dadoA + dadoB

        #Validación de apuesta
        Apuesta = validacionApuesta(creditosParOImpar[indice])  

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
            cantidadGanadasParOImpar[indice] += 1
            cantidadJugadasParOImpar[indice] += 1
            print(f"\n\033[32m¡Acertaste!\033[0m Los números fueron {dadoA} y {dadoB}, y suman {suma}.")

            print(f"Tu ganancia fué de: ${Apuesta}.")
            creditosParOImpar[indice] += Apuesta
            print(f"Tus créditos restantes són ${creditosParOImpar[indice]}.")

            if (creditosParOImpar[indice] > 0.0):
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
            cantidadJugadasParOImpar[indice] += 1
            creditosParOImpar[indice] -= Apuesta
            print(f"\n\033[31m¡Te equivocaste!\033[0m Los números fueron {dadoA} y {dadoB}, y suman {suma}.")
            print(f"Tu pérdida fué de: ${Apuesta}.")
            print(f"Tus créditos són ${creditosParOImpar[indice]}.")

            if (creditosParOImpar[indice] > 0.0):
                # Apostar nuevamente luego de jugar
                print(f"Quiere volver a apostar?(s o n)")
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

####################### REPORTES ########################

def reporteGanadores():
    match opc:
            case "a": ReporteGanadoresNumeroSecreto()
            #case "b": ReporteGanadoresBlackJack()
            #case "c": ReporteGanadoresParOImpar()
            case "s": print('\n ¡GRACIAS POR USAR NUESTRO SISTEMA!')
    if (opc != 's'):
            opc = ''

def reportesCantJugados():
    global nombresUsuariosMayorMenor
    global nombresUsuariosNumeroSecreto
    global nombresUsuariosBlackjack
    global nombresUsuariosParOImpars

    global puntajesMayorMenor

    global cantidadJugadasNumeroSecreto
    global cantidadGanadasNumeroSecreto
    global cantidadPerdidasNumeroSecreto

    global cantidadGanadasBlackjack

    global cantidadJugadasParOImpar
    global cantidadGanadasParOImpar
    global cantidadPerdidasParOImpar

    nombreIngresado = input("Ingrese el nombre a buscar: ").capitalize()

    #Mayor Menor
    try:
        indice = nombresUsuariosMayorMenor.index(nombreIngresado)
        print(f"El jugador {nombreIngresado} tiene una racha máxima de {puntajesMayorMenor[indice]} ganadas")
    except ValueError:
        print("El jugador buscado no jugó al juego Mayor y Menor.")

    #Numero Secreto
    try:
        indice = nombresUsuariosNumeroSecreto.index(nombreIngresado)
        print(f"El jugador {nombreIngresado} jugó {cantidadJugadasNumeroSecreto[indice]} veces al juego Número Secreto.")
    except ValueError:
        print("El jugador buscado no jugó al juego Número Secreto.")    

    input("Presiona enter para volver al menú principal.")

def reporteParImpar():
    global nombresUsuariosParOImpar
    global creditosParOImpar


    for i in range(len(creditosParOImpar)):
        print(f"Usuario: {nombresUsuariosParOImpar[i]} Creditos: {creditosParOImpar[i]}")

    indices = [0,1,2,3,4,5,6,7,8,9]

    sub = [len(creditosParOImpar)]

    sub.sort(key=lambda i: creditosParOImpar[i], reverse=True)

    print(indices)
    
    # for i in range(9):
    #     credito = creditosOrdenados[i]
    #     j = creditosParOImpar.index(credito)
    #     print(f"Usuario: {nombresUsuariosParOImpar[j]} Creditos: {creditosParOImpar[j]}")


def reporteRachaMayorMenor():
    global nombresUsuariosMayorMenor
    global puntajesMayorMenor 

    nombreIngresado = input("Ingrese el nombre a buscar: ").capitalize()

    try:
        indice = nombresUsuariosMayorMenor.index(nombreIngresado)
        print(f"El jugador {nombreIngresado} tiene una racha máxima de {puntajesMayorMenor[indice]} ganadas")
    except ValueError:
        print("El nombre buscado no está en la lista de jugadores.")
        input("Presiona enter para volver al menú principal.")

    
def Reportes():

    opc = ""

    while (opc!="s"):
        print(f""" \033[32m
        |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
        |#|#                                                             #|#|
        |#|#                           REPORTES                          #|#|
        |#|#                                                             #|#|
        \033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|""")
        opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()
    
   
       # Validación de opción de usuario
        while (opc<"a" or opc>"e" and opc!= "s"):
            MenuGeneral()
            opc = input("\033[33m    Opción inválida. Intente nuevamente:  \033[0m").lower()
        match opc:
            #case "a": 
                #case "b": 
                #case "c": 
            case "d": reporteParImpar()
            case "e": reporteRachaMayorMenor()
   
# # Mayor y Menor
# #    global nombresUsuariosMayorMenor
# #    global vecesJugadoMayorMenor
# #    global puntajesMayorMenor 
# #    global creditosMayorMenor
# #    # Numero Secreto
#     global nombresUsuariosNumeroSecreto
#     global cantidadJugadasNumeroSecreto
#     global cantidadGanadasNumeroSecreto 
#     global cantidadPerdidasNumeroSecreto 
# #    # Par o Impar
# #    global nombreUsuarioParOImpar
# #    global vecesJugadoParOImpar
##    global ganadasParOImpar 
# #    global perdidasParOImpar 

#    print(nombresUsuariosParOImpar) 
#    print(cantidadJugadasParOImpar)
#    print(cantidadGanadasParOImpar)
#    print(creditosParOImpar)

#    input()
#    print(f""" \033[32m
# |#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
# |#|#                                                             #|#|
# |#|#                           REPORTES                          #|#|
# |#|#                                                             #|#|
# \033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|
                          
#    Mayor y Menor:\033[0m
#        Nombre de usuario : {nombreUsuarioMayorMenor}
#        Cantidad de veces jugadas: {vecesJugadoMayorMenor}
#        \033[32mMejor puntaje:\033[0m {puntajeMayorMenor}

# \033[32m|#|#|#|#|#|#|#|#|#||#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|

#    Par o Impar:\033[0m
#        Nombre de usuario : {nombreUsuarioParOImpar}
#        Cantidad de veces jugadas: {vecesJugadoParOImpar}
#        Cantidad de \033[32mganadas:\033[0m {ganadasParOImpar}
#        Cantidad de \033[31mperdidas:\033[0m {perdidasParOImpar}

# \033[32m|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|\033[0m
#    """)
#    input("\033[33mPresiona enter para volver al menu principal.\033[0m")#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|#|

# #    Número secreto:\033[0m
# #        Nombre de usuario : {nombreNumeroSecreto}
# #        Cantidad de veces jugadas: {vecesJugadoNumeroSecreto}        
# #        Cantidad de \033[32mganadas:\033[0m {ganadasNumeroSecreto}
# #        Cantidad de \033[31mperdidas:\033[0m {perdidasNumeroSecreto}

# # \033[32m|#|#|#|#|#|#|#|#|#)

####################### Testing de partes individualmente ########################

#MenuGeneral()
#MenuJuegos()

#JuegoMayorMenor()
#JuegoNumeroSecreto()
#JuegoBlackJack()
#JuegoParOImpar()

######################## FUNCIÓN MAIN ########################

opc = "" # así lo obligo a entrar al mientras y lo convierto en un Repetir

while (opc!="s"):

    MenuGeneral()
    
    opc = input("\033[33m    Ingrese su opcion: \033[0m").lower()


    # Validación de opción de usuario
    while (opc<"a" or opc>"e" and opc!= "s"):
        MenuGeneral()
        opc = input("\033[33m    Opción inválida. Intente nuevamente:  \033[0m").lower()
    
    match opc:
        case "a": JuegoMayorMenor()
        case "b": JuegoNumeroSecreto()
        case "c": JuegoBlackJack()
        case "d": JuegoParOImpar()
        case "e": Reportes()
        case "s": print('\n ¡GRACIAS POR USAR NUESTRO SISTEMA!')
    if (opc != 's'):
        opc = ''

            