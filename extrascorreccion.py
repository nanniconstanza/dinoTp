from definiciones import *
from arimaaVersionFinal import *

def posiciones_de_las_piezas(j:Juego)->dict[Pieza,list[Posicion]]:
    '''
    PRE: { juego_bien_formado(j)}
    Args: 
        j (Juego): representa el estado actual del juego como una tripla de la siguiente forma: (t (Tablero), turno (Color), pasosConsumidos (int))
                    donde el tablero *t* es el actual del juego,
                    el color *turno* es el del jugador al que le toca jugar 
                    y *pasosConsumidos* es el numero entero de pasos ya efectuados.

        returns: devuelve un diccionario con las posiciones de cada pieza 
    '''
    res: dict[Pieza,list[Posicion]] ={}
    t:Tablero = j.tablero

    for f in range(ALTO):
        for c in range(ANCHO):
            pos: Posicion = Posicion(f,c)
            casilla: Casilla = t[f][c] # puede ser o vacio o pieza 

            if not hay_casilla_vacia(t, pos):
                pieza: Pieza = Pieza(casilla) # me aseguro que la la clave del dict sea de tipo pieza

                if pieza not in res: # si no esta la inicializo (pieza existe solo si no esta vacia)
                    res[pieza] = [] # creo una lista vacia 

                res[pieza].append(pos) # sumo a la lista vacia previamente creada la pos de la pieza actual que no es vacia

    return res

def movimientos_x_pos(j: Juego, pos: Posicion) -> list[Movimiento]:
    listaDeMovimientos: list[Movimiento] = []
    ds: list[Direccion] =[NORTE,SUR,ESTE,OESTE]

    #MOVER A SECAS
    for d in ds:
        m: Movimiento = Movimiento( MOVER_A_SECAS, pos , [d])
        if puede_realizar_movimiento(j, m):
            listaDeMovimientos.append(m)

    #ARRASTRAR
    for d1 in ds:
        for d2 in ds:
            m: Movimiento = Movimiento( ARRASTRAR, pos , [d1,d2])
            if puede_realizar_movimiento(j, m):
                        listaDeMovimientos.append(m)

    #EMPUJAR
    for d1 in ds:
            for d2 in ds:
                m: Movimiento = Movimiento( EMPUJAR, pos , [d1,d2])
                if puede_realizar_movimiento(j, m):
                            listaDeMovimientos.append(m)
    
    return listaDeMovimientos



def todos_los_movimientos_posibles(j: Juego) -> list[Movimiento]:
    '''
    PRE: {juego_bien_formado(j)}
    Args: j (Juego) :   representa el estado actual del juego como una tripla de la siguiente forma: (t (Tablero), turno (Color), pasosConsumidos (int))
                        donde el tablero *t* es el actual del juego,
                        el color *turno* es el del jugador al que le toca jugar 
                        y *pasosConsumidos* es el numero entero de pasos ya efectuados.

    Returns: una lista con todos los posibles movimientos validos por cada pieza del jugador de turno. 

    '''
    res: list[Movimiento] = []
    posiciones: dict[Pieza,list[Posicion]] = posiciones_de_las_piezas(j)
    turno:Color = j.turno

    for pieza in posiciones:
        if turno == pieza.color:

            for pos in posiciones[pieza]:
                movimientos = movimientos_x_pos(j,pos)

                for m in movimientos:
                    if m not in res:
                        res.append(m)

    return res



                            
'''
EJERCICIOS EXTRAS DEL TM PARA PRACTICAR !!!!
'''

# problema calcular_mapa_de_la_figura(in j : Juego, in f : Figura) : dict⟨Posición, Bool⟩ {
        # requiere { juegoBienFormado(j) } 
        # asegura  { Para toda posición p que se encuentre dentro del tablero, 
        #           la clave p se encuentra definida en el diccionario res. } 
        # asegura  { Para toda posición p que no se encuentre dentro del tablero, 
        #           la clave p NO se encuentra definida en el diccionario res. } 
        # asegura { Para toda posición p que se encuentre dentro del tablero, 
        #           res[p] = true si el tablero contiene una pieza de figura f en la posición p y 
        #           res[p] = false en caso contrario. } }

def calcular_mapa_de_la_figura( j: Juego, f : Figura) -> dict[Posicion,bool]:
    res: dict[Posicion,bool] = {}
    t: Tablero = j.tablero


    for fila in range(ALTO):
         for col in range(ANCHO):
            pos: Posicion = Posicion(fila,col)
            casilla: Casilla = t[fila][col]
            
            if not hay_casilla_vacia(t, pos):
                figura : Figura = casilla.figura
                if figura == f:
                    res[pos] = True
                else:
                    res[pos] = False

            else:
                 res[pos] = False

    return res


# Decimos que el juego está completamente trabado si: 
#             ˆ El jugador actual no puede hacer ningún movimiento. 
#             ˆ Si el jugador actual le pasa el turno al oponente, el oponente tampoco puede hacer ningún movimiento. 
# El objetivo del ejercicio es determinar si un juego está completamente trabado o no.                             


# aux jugadorActualPuedeMover(j : Juego) :
#     = existe m:Movimiento.( movimientoBienFormado(m) ∧ puedeRealizarMovimiento(j, m) ) 

def jugadorActualPuedeMover(j: Juego) -> bool :
    listaDeMovimientos: list[Movimiento] = todos_los_movimientos_posibles(j)
    res: bool = False

    if len(listaDeMovimientos) > 0 :
            res = True

    return res        

# aux juegoCompletamenteTrabado(j : Juego) :
#     = ¬jugadorActualPuedeMover(j) ∧ existe j′:Juego. ( esJuegoConTurnoCambiado(j, j′) ∧ ¬jugadorActualPuedeMover(j′) ) 

# aux esJuegoConTurnoCambiado(j0, j1 : Juego) :
#     = j1.tablero = j0.tablero ∧ j1.turno = oponente(j0.turno) ∧ j1.pasosConsumidos = 0 

                
def juegoCompletamenteTrabado(j: Juego) -> bool :
    t: Tablero = j.tablero
    turnoj: Color = j.turno
    j2: Juego = Juego(t, oponente(turnoj),0) #cumpli la condicion dada por esJuegoConTurnoCambiado
    res: bool = False

    if not jugadorActualPuedeMover(j) and not jugadorActualPuedeMover(j2):
         res =  True

    return res


# problema juego_completamente_trabado(in j : Juego) : Bool { 
#     requiere { juegoBienFormado(j) } 
#     asegura  { res = true ←→ juegoCompletamenteTrabado(j) } }

def juego_completamente_trabado(j : Juego) -> bool:

     return juegoCompletamenteTrabado(j)


