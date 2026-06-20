# Importamos la libreria que se utilizara para generar
# las jugadas de la PC de forma aleatoria
import random

puntaje1 = puntajePC = 0

# Pedimos los datos del juego
jugador1 = input("Digite el nombre del jugador: ")
rondas = int(input("Digite el numero de rondas: "))

# Utilizamos la estructura ciclica for para controlar
# las rondas del juego
for r in range(0, rondas):

    print("Ronda #", r + 1)

    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")

    opcion = int(input("Seleccione una opcion: "))

    # Verificamos la opcion elegida por el jugador
    if opcion == 1:
        jugadaJugador = "Piedra"

    elif opcion == 2:
        jugadaJugador = "Papel"

    else:
        jugadaJugador = "Tijera"

    # Generamos la jugada de la PC
    numeroPC = random.randint(1,3)

    if numeroPC == 1:
        jugadaPC = "Piedra"

    elif numeroPC == 2:
        jugadaPC = "Papel"

    else:
        jugadaPC = "Tijera"

    # Mostramos las jugadas
    print(jugador1, "eligio:", jugadaJugador)
    print("PC eligio:", jugadaPC)

    # Verificamos las reglas del juego
    if jugadaJugador == jugadaPC:
        print("Empate")

    elif jugadaJugador == "Piedra" and jugadaPC == "Tijera":
        print("Gana", jugador1)
        puntaje1 += 1

    elif jugadaJugador == "Papel" and jugadaPC == "Piedra":
        print("Gana", jugador1)
        puntaje1 += 1

    elif jugadaJugador == "Tijera" and jugadaPC == "Papel":
        print("Gana", jugador1)
        puntaje1 += 1

    else:
        print("Gana la PC")
        puntajePC += 1

    print("---------------------")

# Mostramos los resultados finales
print("Jugador:", jugador1)
print("Puntaje:", puntaje1)
print("-------------------")
print("Jugador: PC")
print("Puntaje:", puntajePC)
print("-------------------")

# Establecemos el ganador
if puntaje1 > puntajePC:
    print("Ganador:", jugador1)

elif puntajePC > puntaje1:
    print("Ganador: PC")

else:
    print("Empate")