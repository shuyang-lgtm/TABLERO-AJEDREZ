# VARIABLES

tamano_tablero: int = 8 # Fijamos el tamaño 8x8 del tablero
letra_valida: str = ' abcdefgh' # Fijamos las letras que indican las columnas del tablero
numeros_validos: str = '87654321' # Fijamos las letras que indican las filas del tablero

# Esta variable formada por listas representa visualmente las piezas del tablero de ajedrez 
# para cuando se imprime en la terminal una única vez
tablero_simbolo: list[list[str]] = [
    ['\u265C', '\u265E', '\u265D', '\u265B', '\u265A', '\u265D','\u265E', '\u265C' ],
    ['\u265F', '\u265F', '\u265F', '\u265F', '\u265F', '\u265F', '\u265F', '\u265F'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['\u2659', '\u2659', '\u2659', '\u2659', '\u2659', '\u2659','\u2659', '\u2659' ],
    ['\u2656', '\u2658', '\u2657', '\u2655', '\u2654', '\u2657', '\u2658', '\u2656'],
]

# Esta variable formada por listas representa en el código los nombres de las piezas del tablero
# Se usa para cuando escogemos una casilla y se necesita saber cuál es la pieza que hay ahí
tablero_nombre: list[list[str]] = [
    ['Torre negra', 'Caballo negro', 'Alfil negro', 'Dama negra', 'Rey negro', 'Alfil negro','Caballo negro', 'Torre negra' ],
    ['Peon negro', 'Peon negro', 'Peon negro', 'Peon negro', 'Peon negro', 'Peon negro', 'Peon negro', 'Peon negro'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['·', '·', '·', '·', '·', '·', '·', '·'],
    ['Peon blanco', 'Peon blanco', 'Peon blanco', 'Peon blanco', 'Peon blanco', 'Peon blanco','Peon blanco', 'Peon blanco' ],
    ['Torre blanco', 'Caballo blanco', 'Alfil blanco', 'Dama blanco', 'Rey blanco', 'Alfil blanco','Caballo blanco', 'Torre blanco' ],
]

# FUNCIONES

def imprimir_tablero(simbolo: list[list[str]]) -> None:
    for letra in letra_valida:
        # Imprime cada letra válida en orden y al final en vez de hacer un salto de línea, pone un espacio
        print(letra, end = ' ')
    print()

    # Imprime el resto de filas del tablero 
    for fila in range(tamano_tablero):
     # Esta primera parte va impriendo la primera columna que son números y al final en vez de hacer un salto de línea, pone un espacio
        print(numeros_validos[fila], end = ' ')

        # Esta segunda parte imprime el reston de la fila, rellenándolo acorde con la variable tablero_simbolo creado antes
        for columna in range(tamano_tablero):
            # Accede a una posición concreata del tablero para imprimir y deja el espacio, en vez de un salto de linea 
            print(tablero_simbolo[fila][columna], end=' ')
        print()

def es_casilla_valida(casilla: str) -> bool:
    return len(casilla)== 2 and casilla[0] in letra_valida and casilla[1] in numeros_validos

def convertir_casilla(casilla: str) -> None:
    letra_columna: str = casilla[0]
    columna: int = 0
    if letra_columna == "a":
        columna: int = 0
    elif letra_columna == "b":
        columna: int = 1
    elif letra_columna == "c":
        columna: int = 2
    elif letra_columna == "d":
        columna: int = 3
    elif letra_columna == "e":
        columna: int = 4
    elif letra_columna == "f":
        columna: int = 5
    elif letra_columna == "g":
        columna: int = 6
    elif letra_columna == "h":
        columna: int = 7

    fila_tablero: int = tamano_tablero - int(casilla[1])
    nombre_pieza: str = tablero_nombre[fila_tablero][columna]

    obtener_pieza(casilla, nombre_pieza)


def obtener_pieza(casilla, nombre_pieza: str) -> None:
    if nombre_pieza != "·":
        print(f"En la casilla {casilla} hay: {nombre_pieza}")
    else:
        print(f"La casilla {casilla} está vacía")
    
# IMPRESIÓN ÚNICA DEL TABLERO DE AJEDREZ

imprimir_tablero(tablero_simbolo)

# JUEGO DE TURNOS Y CASILLAS

estado: str = "turno_blancas" # SIEMPRE empieza así

# Mientras que el estado del usuario no sea igual a salir, se hará el bucle
# Como el estado siempre empieza siendo el turno de las blancas, el bucle while siempre se ejecuta
while estado != "salir":

    #Realiza este código cuando es el turno de las blancas
    if estado == "turno_blancas":
        # mostrar 'Turno de las blancas' y pedimos la casilla
        print(" ")
        print('Turno de las blancas') 
        print(" ")
        casilla = str(input("Casilla a consultar (o 'salir' para terminar): "))

        # si el usuario escribe "salir" -> estado = "salir"
        if casilla == "salir":
            estado = "salir"
        
        # Esta linea hace tres comprobaciones para el input del usuario en casilla:
        # que el input sea de dos caracteres, que el primer caracter este dentro de las letras validas
        # y que el segundo caracter este dentro de los numero validos, si no lo esta, imprimira que no es una casilla valida 
        # y preguntara de nuevo, mantenuendo el turno correspondiente
        elif es_casilla_valida(casilla):
            convertir_casilla(casilla)

            estado: str = "turno_negras"
        else:
            print("Casilla no válida")

    # Los mismos comentarios que el turno de las blancas pero para las negras
    elif estado == "turno_negras":
        print(" ")
        print('Turno de las negras')
        print(" ")
        casilla = str(input("Casilla a consultar (o 'salir' para terminar): "))
        
        # si el usuario escribe "salir" -> estado = "salir"
        if casilla == "salir":
            estado = "salir"
        # si el formato no es válido -> mostrar aviso, estado NO cambia
        elif es_casilla_valida(casilla):
            convertir_casilla(casilla)

            estado: str = "turno_blancas"
        else:
            print("Casilla no válida")

