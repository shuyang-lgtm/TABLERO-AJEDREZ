"""Proyecto de ajedrez - Entrega 2: piezas que se mueven.

PUNTO DE ENTRADA: este archivo. Se ejecuta con:  python ajedrez.py

Partida entre dos jugadores humanos por consola: reglas de las seis piezas,
coronacion automatica a dama, jaque, jaque mate, rey ahogado, guardado y carga
de la partida (partida.txt) y exportacion a CSV (partida.csv).

Convenio interno: una casilla es una tupla (fila, columna) con valores de 0 a 7,
donde la fila 0 es la fila 1 del ajedrez ("e2" -> (1, 4)).
"""
from __future__ import annotations

import csv
import os
from collections.abc import Callable
from typing import Any, TextIO

# ---------- VARIABLES -----------

tamano_tablero: int = 8 # Fijamos el tamaño 8x8 del tablero
letra_valida: str = ' abcdefgh' # Fijamos las letras que indican las columnas del tablero
numeros_validos: str = '87654321' # Fijamos las letras que indican las filas del tablero

# Esta variable formada por listas representa visualmente las piezas del tablero de ajedrez 
# Se usa para colocar la posición inicial: cada pieza guarda el símbolo que le corresponde aquí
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
# Se usa para colocar la posición inicial: de aquí sale el tipo y el color de cada pieza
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

# Rutas de los ficheros de la Entrega 2: se crean junto a este archivo .py,
# da igual desde qué carpeta se ejecute el programa
carpeta_programa: str = os.path.dirname(os.path.abspath(__file__))
ruta_partida: str = os.path.join(carpeta_programa, "partida.txt")
ruta_csv: str = os.path.join(carpeta_programa, "partida.csv")

# ---------- CLASE: PIEZA ---------- 

class Pieza:
    """Pieza de ajedrez genérica."""

    def __init__(self, color: str, simbolo: str, nombre: str) -> None:
        """Guarda el color, el símbolo y el nombre de la pieza."""
        self.color: str = color  # "blancas" o "negras"
        self.simbolo: str = simbolo
        self.nombre: str = nombre

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """True si la pieza puede ir de origen a destino según sus reglas.

        No comprueba el jaque ni si el destino tiene una pieza propia.
        """
        return False  # cada subclase lo redefine


class Torre(Pieza):
    """Se mueve en línea recta por filas o columnas."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea una torre del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Torre")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Misma fila o misma columna, con el camino libre."""
        if origen[0] != destino[0] and origen[1] != destino[1]:
            return False
        return tablero.camino_libre(origen, destino)


class Alfil(Pieza):
    """Se mueve en diagonal."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea un alfil del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Alfil")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Diagonal (misma diferencia de filas que de columnas), camino libre."""
        dif_fila: int = abs(destino[0] - origen[0])
        dif_columna: int = abs(destino[1] - origen[1])
        if dif_fila != dif_columna or dif_fila == 0:
            return False
        return tablero.camino_libre(origen, destino)


class Dama(Pieza):
    """Se mueve como una torre o como un alfil."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea una dama del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Dama")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Recto o diagonal, con el camino libre."""
        dif_fila: int = abs(destino[0] - origen[0])
        dif_columna: int = abs(destino[1] - origen[1])
        es_recto: bool = dif_fila == 0 or dif_columna == 0
        es_diagonal: bool = dif_fila == dif_columna
        if not (es_recto or es_diagonal):
            return False
        return tablero.camino_libre(origen, destino)


class Caballo(Pieza):
    """Se mueve en L y es la única pieza que salta."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea un caballo del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Caballo")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Dos casillas en un sentido y una en el perpendicular."""
        dif_fila: int = abs(destino[0] - origen[0])
        dif_columna: int = abs(destino[1] - origen[1])
        return (dif_fila, dif_columna) in ((1, 2), (2, 1))


class Rey(Pieza):
    """Se mueve una casilla en cualquier dirección."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea un rey del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Rey")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Una casilla en recto o en diagonal."""
        dif_fila: int = abs(destino[0] - origen[0])
        dif_columna: int = abs(destino[1] - origen[1])
        return max(dif_fila, dif_columna) == 1


class Peon(Pieza):
    """Avanza hacia delante y captura en diagonal."""

    def __init__(self, color: str, simbolo: str) -> None:
        """Crea un peón del color y con el símbolo indicados."""
        super().__init__(color, simbolo, "Peon")

    def es_movimiento_valido(self, tablero: "Tablero", origen: tuple[int, int],
                             destino: tuple[int, int]) -> bool:
        """Avance de 1 (o 2 desde la fila inicial) a casilla vacía; captura en diagonal."""
        direccion: int = 1 if self.color == "blancas" else -1
        fila_inicial: int = 1 if self.color == "blancas" else 6
        dif_fila: int = destino[0] - origen[0]
        dif_columna: int = destino[1] - origen[1]
        pieza_destino: Pieza | None = tablero.obtener_pieza(destino)

        if dif_columna == 0:
            if dif_fila == direccion:
                return pieza_destino is None
            if dif_fila == 2 * direccion and origen[0] == fila_inicial:
                intermedia: tuple[int, int] = (origen[0] + direccion, origen[1])
                return pieza_destino is None and tablero.obtener_pieza(intermedia) is None
            return False

        if abs(dif_columna) == 1 and dif_fila == direccion:
            return pieza_destino is not None and pieza_destino.color != self.color
        return False


# ---------- CLASE: TABLERO ---------- 

class Tablero:
    """Guarda la posición de las piezas y las operaciones sobre el tablero."""

    def __init__(self) -> None:
        """Crea el tablero y coloca la posición inicial."""
        self.casillas: list[list[Pieza | None]] = []  # 8 filas de 8 casillas
        self.colocar_posicion_inicial()

    def colocar_posicion_inicial(self) -> None:
        """Rellena el tablero con la posición inicial, usando
        tablero_nombre (tipo y color) y tablero_simbolo (símbolo)."""
        clases: dict[str, Callable[[str, str], Pieza]] = {
            "Torre": Torre, "Caballo": Caballo, "Alfil": Alfil,
            "Dama": Dama, "Rey": Rey, "Peon": Peon,
        }
        # fila 0 interna = fila 1 del ajedrez, que es la ÚLTIMA lista de tablero_nombre
        self.casillas = [[None] * tamano_tablero for _ in range(tamano_tablero)]
        for fila_lista in range(tamano_tablero):
            for columna in range(tamano_tablero):
                nombre: str = tablero_nombre[fila_lista][columna]
                if nombre == "·":
                    continue
                partes: list[str] = nombre.split()
                color: str = "blancas" if partes[1] == "blanco" else "negras"
                simbolo: str = tablero_simbolo[fila_lista][columna]
                self.casillas[tamano_tablero - 1 - fila_lista][columna] = \
                    clases[partes[0]](color, simbolo)

    def obtener_pieza(self, casilla: tuple[int, int]) -> Pieza | None:
        """Devuelve la pieza de una casilla (None si está vacía)."""
        return self.casillas[casilla[0]][casilla[1]]

    def imprimir_tablero(self) -> None:
        """Imprime el tablero actual con la fila 8 arriba y coordenadas a-h / 1-8."""
        for letra in letra_valida:
            # Imprime cada letra válida y, en vez de un salto de línea, pone un espacio
            print(letra, end = ' ')
        print()
        for fila in range(tamano_tablero):
            # Primera columna: el número de la fila
            print(numeros_validos[fila], end = ' ')
            for columna in range(tamano_tablero):
                pieza: Pieza | None = self.casillas[tamano_tablero - 1 - fila][columna]
                print(pieza.simbolo if pieza is not None else '·', end=' ')
            print()

    def camino_libre(self, origen: tuple[int, int], destino: tuple[int, int]) -> bool:
        """True si no hay piezas ENTRE origen y destino (ambos excluidos).

        Solo vale para movimientos en línea recta o en diagonal.
        """
        paso_fila: int = (destino[0] > origen[0]) - (destino[0] < origen[0])
        paso_columna: int = (destino[1] > origen[1]) - (destino[1] < origen[1])
        fila: int = origen[0] + paso_fila
        columna: int = origen[1] + paso_columna
        while (fila, columna) != destino:
            if self.casillas[fila][columna] is not None:
                return False
            fila += paso_fila
            columna += paso_columna
        return True

    def mover_pieza(self, origen: tuple[int, int], destino: tuple[int, int]) -> None:
        """Mueve una pieza (ya validado): gestiona la captura y la coronación."""
        pieza: Pieza | None = self.casillas[origen[0]][origen[1]]
        if pieza is None:
            return
        self.casillas[destino[0]][destino[1]] = pieza  # si había algo, queda capturado
        self.casillas[origen[0]][origen[1]] = None
        ultima_fila: int = tamano_tablero - 1 if pieza.color == "blancas" else 0
        if isinstance(pieza, Peon) and destino[0] == ultima_fila:
            # símbolo de la dama sacado de tablero_simbolo (fila 8 = negras, fila 1 = blancas)
            simbolo_dama: str = tablero_simbolo[7][3] if pieza.color == "blancas" \
                else tablero_simbolo[0][3]
            self.casillas[destino[0]][destino[1]] = Dama(pieza.color, simbolo_dama)

    def buscar_rey(self, color: str) -> tuple[int, int] | None:
        """Devuelve la casilla del rey de ese color."""
        for fila in range(tamano_tablero):
            for columna in range(tamano_tablero):
                pieza: Pieza | None = self.casillas[fila][columna]
                if isinstance(pieza, Rey) and pieza.color == color:
                    return (fila, columna)
        return None

    def casilla_atacada(self, casilla: tuple[int, int], color_atacante: str) -> bool:
        """True si alguna pieza de color_atacante podría moverse a esa casilla."""
        for fila in range(tamano_tablero):
            for columna in range(tamano_tablero):
                pieza: Pieza | None = self.casillas[fila][columna]
                if pieza is None or pieza.color != color_atacante:
                    continue
                if (fila, columna) != casilla and \
                        pieza.es_movimiento_valido(self, (fila, columna), casilla):
                    return True
        return False

    def esta_en_jaque(self, color: str) -> bool:
        """True si el rey de ese color está siendo atacado."""
        rey: tuple[int, int] | None = self.buscar_rey(color)
        if rey is None:
            return False
        return self.casilla_atacada(rey, color_contrario(color))

    def deja_rey_en_jaque(self, origen: tuple[int, int], destino: tuple[int, int],
                          color: str) -> bool:
        """Simula el movimiento, mira si el rey de ese color queda en jaque y lo deshace."""
        pieza_origen: Pieza | None = self.casillas[origen[0]][origen[1]]
        pieza_destino: Pieza | None = self.casillas[destino[0]][destino[1]]
        self.casillas[destino[0]][destino[1]] = pieza_origen
        self.casillas[origen[0]][origen[1]] = None
        en_jaque: bool = self.esta_en_jaque(color)
        self.casillas[origen[0]][origen[1]] = pieza_origen
        self.casillas[destino[0]][destino[1]] = pieza_destino
        return en_jaque

    def motivo_rechazo(self, origen: tuple[int, int], destino: tuple[int, int],
                       color: str) -> str:
        """Devuelve el motivo por el que el movimiento no vale, o '' si es válido."""
        if origen == destino:
            return "El origen y el destino son la misma casilla."
        pieza: Pieza | None = self.obtener_pieza(origen)
        if pieza is None:
            return "No hay ninguna pieza en la casilla de origen."
        if pieza.color != color:
            return f"Esa pieza no es tuya: es el turno de las {color}."
        objetivo: Pieza | None = self.obtener_pieza(destino)
        if objetivo is not None and objetivo.color == color:
            return "La casilla de destino está ocupada por una pieza propia."
        if not pieza.es_movimiento_valido(self, origen, destino):
            return f"Movimiento no permitido para esta pieza ({pieza.nombre.lower()})."
        if self.deja_rey_en_jaque(origen, destino, color):
            return "Ese movimiento deja a tu propio rey en jaque."
        return ""

    def tiene_movimientos_validos(self, color: str) -> bool:
        """True si ese color tiene al menos un movimiento válido."""
        for fila in range(tamano_tablero):
            for columna in range(tamano_tablero):
                pieza: Pieza | None = self.casillas[fila][columna]
                if pieza is None or pieza.color != color:
                    continue
                for fila_destino in range(tamano_tablero):
                    for columna_destino in range(tamano_tablero):
                        if self.motivo_rechazo((fila, columna),
                                               (fila_destino, columna_destino), color) == "":
                            return True
        return False


# ---------- FUNCIONES -----------

def color_contrario(color: str) -> str:
    """Devuelve el color rival."""
    return "negras" if color == "blancas" else "blancas"


def es_casilla_valida(casilla: str) -> bool:
    """True si la casilla es una letra de a a h seguida de un número del 1 al 8."""
    return len(casilla) == 2 and casilla[0] in letra_valida[1:] and casilla[1] in numeros_validos


def convertir_casilla(casilla: str) -> tuple[int, int]:
    """Convierte 'e2' en la tupla (fila, columna) (1, 4). La casilla debe ser válida."""
    columna: int = letra_valida.index(casilla[0]) - 1  # letra_valida empieza con un espacio
    fila: int = int(casilla[1]) - 1
    return (fila, columna)


def parsear_movimiento(texto: str) -> tuple[str, str] | None:
    """Limpia el texto del usuario y devuelve (origen, destino), o None si el formato no vale."""
    partes: list[str] = texto.strip().lower().split()
    if len(partes) != 2:
        return None
    if not (es_casilla_valida(partes[0]) and es_casilla_valida(partes[1])):
        return None
    return (partes[0], partes[1])


def guardar_historial(movimientos: list[str], ruta: str) -> None:
    """Reescribe el fichero con el historial, un movimiento por línea."""
    fichero: TextIO
    with open(ruta, "w", encoding="utf-8") as fichero:
        for movimiento in movimientos:
            fichero.write(movimiento + "\n")


def cargar_historial(ruta: str) -> list[str]:
    """Lee el historial del fichero (lista vacía si no existe). Ignora líneas vacías."""
    movimientos: list[str] = []
    if not os.path.exists(ruta):
        return movimientos
    fichero: TextIO
    with open(ruta, "r", encoding="utf-8") as fichero:
        for linea in fichero:
            limpia: str = linea.strip()
            if limpia != "":
                movimientos.append(limpia)
    return movimientos


def exportar_historial_csv(movimientos: list[str], ruta: str) -> None:
    """Escribe el CSV con cabecera numero,turno,origen,destino."""
    fichero: TextIO
    with open(ruta, "w", newline="", encoding="utf-8") as fichero:
        escritor: Any = csv.writer(fichero)
        escritor.writerow(["numero", "turno", "origen", "destino"])
        for numero, movimiento in enumerate(movimientos, start=1):
            partes: list[str] = movimiento.split()
            turno: str = "blancas" if numero % 2 == 1 else "negras"
            escritor.writerow([numero, turno, partes[0], partes[1]])


def reconstruir_partida(movimientos: list[str]) -> tuple[Tablero | None, str]:
    """Aplica los movimientos sobre un tablero nuevo.

    Devuelve (tablero, resultado) con resultado "ok", "invalido" o "terminada".
    """
    nuevo: Tablero = Tablero()
    color: str = "blancas"
    for movimiento in movimientos:
        par: tuple[str, str] | None = parsear_movimiento(movimiento)
        if par is None:
            return (None, "invalido")
        origen: tuple[int, int] = convertir_casilla(par[0])
        destino: tuple[int, int] = convertir_casilla(par[1])
        if nuevo.motivo_rechazo(origen, destino, color) != "":
            return (None, "invalido")
        nuevo.mover_pieza(origen, destino)
        color = color_contrario(color)
    if not nuevo.tiene_movimientos_validos(color):
        return (nuevo, "terminada")
    return (nuevo, "ok")


def jugar_turno(tablero: Tablero, color: str, movimientos: list[str]) -> str:
    """Pide y procesa una orden del jugador de ese color.

    Devuelve "repetir" (el turno no cambia), "siguiente" (se aplicó un
    movimiento y sigue la partida) o "fin" (salir, mate o ahogado).
    """
    print(" ")
    print(f"Turno de las {color}")
    orden: str = input("Movimiento (ej. e2 e4), 'exportar' o 'salir': ").strip().lower()

    if orden == "salir":
        print("Fin de la partida.")
        return "fin"
    if orden == "exportar":
        exportar_historial_csv(movimientos, ruta_csv)
        print(f"Historial exportado a {ruta_csv}")
        return "repetir"

    par: tuple[str, str] | None = parsear_movimiento(orden)
    if par is None:
        print("Formato no válido. Escribe origen y destino, por ejemplo: e2 e4")
        return "repetir"

    origen: tuple[int, int] = convertir_casilla(par[0])
    destino: tuple[int, int] = convertir_casilla(par[1])
    motivo: str = tablero.motivo_rechazo(origen, destino, color)
    if motivo != "":
        print(f"Movimiento rechazado: {motivo}")
        return "repetir"

    tablero.mover_pieza(origen, destino)
    movimientos.append(f"{par[0]} {par[1]}")
    guardar_historial(movimientos, ruta_partida)
    print(f"Movimiento aplicado: {par[0]} -> {par[1]}")
    tablero.imprimir_tablero()

    rival: str = color_contrario(color)
    en_jaque: bool = tablero.esta_en_jaque(rival)
    if not tablero.tiene_movimientos_validos(rival):
        if en_jaque:
            print(f"Jaque mate. Ganan las {color}.")
        else:
            print("Rey ahogado. Tablas.")
        return "fin"
    if en_jaque:
        print(f"Jaque a las {rival}.")
    return "siguiente"

# ----- IMPRESIÓN DEL TABLERO DE AJEDREZ AL ARRANCAR ------

tablero: Tablero = Tablero()
movimientos: list[str] = []
estado: str = "turno_blancas" # SIEMPRE empieza así (salvo si se carga una partida)

tablero.imprimir_tablero()

# ----- ¿CONTINUAR UNA PARTIDA GUARDADA? ------

if os.path.exists(ruta_partida):
    print(" ")
    respuesta: str = input("Hay una partida guardada. ¿Continuar? (s/n): ").strip().lower()
    if respuesta == "s":
        guardados: list[str] = cargar_historial(ruta_partida)
        cargado: Tablero | None
        resultado: str
        cargado, resultado = reconstruir_partida(guardados)
        if cargado is None:
            print("El archivo guardado no es válido. Se empieza una partida nueva.")
        elif resultado == "terminada":
            print("La partida guardada ya había terminado. Se empieza una nueva.")
        else:
            tablero = cargado
            movimientos = guardados
            estado = "turno_negras" if len(movimientos) % 2 == 1 else "turno_blancas"
            print("Partida cargada:")
            tablero.imprimir_tablero()

# ---------- PROGRAMA PRINCIPAL DE BUCLES ---------- 

while estado != "fin_partida":

    if estado == "turno_blancas":
        accion: str = jugar_turno(tablero, "blancas", movimientos)
        if accion == "fin":
            estado = "fin_partida"
        elif accion == "siguiente":
            estado = "turno_negras"
        # si es "repetir", el estado NO cambia

    elif estado == "turno_negras":
        accion = jugar_turno(tablero, "negras", movimientos)
        if accion == "fin":
            estado = "fin_partida"
        elif accion == "siguiente":
            estado = "turno_blancas"
