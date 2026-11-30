# EJERCICIO 1 EXTRA ----------------------------------------------------------------------------
class test_posiciones_de_las_piezas(unittest.TestCase):

    def test_sin_piezas(self):
        t = tablero_8x8_vacio()
        j = Juego(t , DORADO, 0)
        self.assertEqual(posiciones_de_las_piezas(j),{})

    def test_figuras_iguales_distinto_color(self):
        t = leer_tablero([
            '--d----D', #7
            '--------', #6
            '--------', #5
            '--------', #4
            '---D----', #3
            '-----d--', #2
            '--------', #1
            '--------', #0
            #01234567
            ])
        j = Juego(t , DORADO, 0)
        self.assertEqual((posiciones_de_las_piezas(j)) , {Pieza(PERRO, PLATEADO): [Posicion(2,5), Posicion(7,2)] , Pieza(PERRO, DORADO) : [Posicion(3,3),Posicion(7,7)]})

    def test_figuras_distintas_mismo_color(self):
            t = leer_tablero([
                '--H-----', #7
                '--------', #6
                '--------', #5
                '--------', #4
                '---D----', #3
                '-----r--', #2
                'h-------', #1
                '--------', #0
                #01234567
                ])
            j = Juego(t , PLATEADO, 0)
            self.assertEqual((posiciones_de_las_piezas(j)) , {Pieza(CABALLO, PLATEADO): [Posicion(1,0)] , Pieza(CONEJO, PLATEADO) : [Posicion(2,5)], Pieza(PERRO, DORADO) : [Posicion(3,3)], Pieza(CABALLO, DORADO) : [Posicion(7,2)]})

    def test_una_pieza(self):
        t = leer_tablero([
            'H-------', #7
            '--------', #6
            '--------', #5
            '--------', #4
            '--------', #3
            '--------', #2
            '--------', #1
            '--------', #0
            #01234567
            ])
        j = Juego(t , PLATEADO, 0)
        self.assertEqual((posiciones_de_las_piezas(j)) , {Pieza(CABALLO, DORADO): [Posicion(7,0)]})

# EJERCICIO 2 EXTRA -----------------------------------------------------------------------------

class test_movimientos_x_pos(unittest.TestCase):
    def test_movimiento_en_vacia(self):
        t = tablero_8x8_vacio()
        j = Juego(t, DORADO, 2)
        resultado_esperado = []
        self.assertEqual(movimientos_x_pos(j, Posicion(0,0)) , resultado_esperado)

    def test_movimiento_solo_MOVER_A_SECAS(self):
        t = leer_tablero([
            'rr-----r', #7
            'c-----me', #6
            '---Ed---', #5
            '-M------', #4
            '--------', #3
            '-rrrr---', #2
            '-H---DCC', #1
            '--------', #0
            #01234567
            ])
        j = Juego(t, DORADO, 2)
        resultado_esperado = [Movimiento(MOVER_A_SECAS, Posicion(4,1), [NORTE]), Movimiento(MOVER_A_SECAS, Posicion(4,1), [SUR]), Movimiento(MOVER_A_SECAS, Posicion(4,1), [ESTE]), Movimiento(MOVER_A_SECAS, Posicion(4,1), [OESTE])]
        self.assertEqual(movimientos_x_pos(j, Posicion(4,1)) , resultado_esperado)

    #def test_movimiento_x_pos_ARRASTRAR_y_EMPUJAR(self):

class test_todos_los_movimientos_posibles(unittest.TestCase):
    def test_movs_dorados(self):
        def tablero_ejemplo_hyr():
            return leer_tablero([
              'h-------', #7
              '--------', #6
              '--------', #5
              '--------', #4
              '--------', #3
              '--------', #2
              '-------R', #1
              '-------H', #0
              #01234567
            ])
        juegoprueba2 = Juego(tablero_ejemplo_hyr(), DORADO, 0)
        res_esperado = [Movimiento(MOVER_A_SECAS,Posicion(0,7),[OESTE]) , Movimiento(MOVER_A_SECAS,Posicion(1,7),[NORTE]), Movimiento(MOVER_A_SECAS,Posicion(1,7),[OESTE]) ]
        self.assertEqual(todos_los_movimientos_posibles(juegoprueba2) , res_esperado)

    def test_vacio_PLATEADO(self):
        t = tablero_8x8_vacio()
        res_esperado = []
        juegoprueba3 = Juego(t, PLATEADO, 0)
        self.assertEqual(todos_los_movimientos_posibles(juegoprueba3), res_esperado)

    def test_vacio_DORADO(self):
        t = leer_tablero([
            '--------', #7
            '--------', #6
            '--------', #5
            '--------', #4
            '--------', #3
            '--------', #2
            '--------', #1
            '---------', #0
            #012345678
        ])
        j = Juego(t,DORADO,1)
        listaDeMovimientos: list[Movimiento]=[]
        pruebaJuego:list[Movimiento]= todos_los_movimientos_posibles(j)

        self.assertEqual(listaDeMovimientos,pruebaJuego)
        
