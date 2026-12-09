import random as rd
import pygame as pg
import sys

pg.init()

largura, altura = 600, 400
tamanho_bloco = 20
FPS = 20

tela = pg.display.set_mode((largura, altura))
pg.display.set_caption("jogo da cobrinha")

relogio = pg.time.Clock()
fonte = pg.font.SysFont("arial", 22, bold=True)

preto = (18, 18, 18)
verde = (46, 204, 113)
verde_claro = (88, 214, 141)
vermelho = (231, 76, 60)
branco = (240, 240, 240)

def gerar_comida(cobra):
    while True:
        
        x = rd.randrange(0, largura, tamanho_bloco)
        y = rd.randrange(0, altura, tamanho_bloco)

        if [x, y] not in cobra:
            return [x, y]