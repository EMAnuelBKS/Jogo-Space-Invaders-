import jogo
from PPlay.window import *
from PPlay.keyboard import *
from PPlay.mouse import *
from PPlay.gameimage import *
from PPlay.sprite import *
from menu import *
from jogo import *

# Definição da Função DIFICULDADE
def dificuldade():

    # Definição da Janela da aba de DIFICULDADE, seu título e tamanho
    janela_dificuldade = Window(900, 700)
    janela_dificuldade.set_title("DIFICULDADE - Space Invaders")
    janela_dificuldade.set_background_color([0, 0, 0])

    # Definição do Cenário e dos Botões de DIFICULDADE com atribuição de imagens
    background = GameImage("imagens/background.jpg")
    button_easy = GameImage("imagens/Botão  Genérico.png")
    button_medium = GameImage("imagens/Botão  Genérico.png")
    button_hard = GameImage("imagens/Botão  Genérico.png")

    # Pensei no botões com largura 230 e altura 120


    # Posição dos Botões
    ''' Coordenada x centraliza os botões na metade da largura da janela, coordenada y mantém 
        um espaçamento igual entre os botões partindo de um y inicial, 200 nesse caso'''
    button_easy.x = janela_dificuldade.width / 2 - button_easy.width / 2
    button_easy.y = 200

    button_medium.x = janela_dificuldade.width / 2 - button_easy.width / 2
    button_medium.y = button_easy.y + 1.3 * button_medium.height

    button_hard.x = janela_dificuldade.width / 2 - button_easy.width / 2
    button_hard.y = button_medium.y + 1.3 * button_hard.height

    # Definição da variável do Teclado e do Mouse.
    keyboard = Window.get_keyboard()
    mouse = Window.get_mouse()
    voltar = False


    # Game loop janela Dificuldade
    while True:
        # Condicional para Voltar à tela anterior
        if keyboard.key_pressed("esc"):
            voltar = True
            break;

        # Desenhando elementos na aba de DIFICULDADE
        background.draw()
        button_easy.draw()
        button_medium.draw()
        button_hard.draw()

        # Escrita de texto do título "SELECIONE A DIFICULDADE" (Tamanho 36, Branco, Negrito, Itálico)
        janela_dificuldade.draw_text("SELECIONE A DIFICULDADE", janela_dificuldade.width / 2 - button_easy.width/1.2,
                                     100, size=36, color="white",
                                     font_name="Arial", bold=True, italic=True)

        # Caso os botões não tenham texto
        # Escrita de texto para o botão FÁCIL (Tamanho 24, Verde, Negrito)
        janela_dificuldade.draw_text("FÁCIL", janela_dificuldade.width / 2 - button_easy.width / 7,
                                     button_easy.y + button_easy.height / 3, size=24, color="green",
                                     font_name="Arial", bold=True, italic=False)

        #Escrita de texto para o botão MÉDIO (Tamanho 24, Amarelo, Negrito)
        janela_dificuldade.draw_text("MÉDIO", button_medium.x + button_medium.width / 2.8,
                                     button_medium.y + button_medium.height / 3, size=24, color="yellow",
                                     font_name="Arial", bold=True, italic=False)

        #Escrita de texto para o botão DIFÍCIL (Tamanho 24, Vermelho, Negrito)
        janela_dificuldade.draw_text("DIFÍCIL", button_hard.x + button_hard.width / 3,
                                     button_hard.y + button_hard.height / 3, size=24, color="red",
                                     font_name="Arial", bold=True, italic=False)


        '''    Observação sobre as Escritas de Texto:
            - Pelo fato das escritas de textos terem sido codificadas manualemnte e terem tamanhos de caracteres
            diferentes, essas escritas não estão alinhadas perfeitamente e as fórmulas de suas coordenadas X foram 
            feitas de forma dinâmica (através de várias tentativas) buscando um certo alinhamento.

            - A coordenada Y de todas as escritas de textos dos Botões seguiram o seguinte padrão:
                Botão.y + Botão.height / 3.
        '''

        if mouse.is_button_pressed(1) and mouse.is_over_area([button_easy.x, button_easy.y],
                                                             [button_easy.x + button_easy.width,
                                                              button_easy.y + button_easy.height]):
            jogo.jogo(1)
            break #chama a função jogo com nivel 1


        if mouse.is_button_pressed(1) and mouse.is_over_area([button_medium.x, button_medium.y],
                                                             [button_medium.x + button_medium.width,
                                                              button_medium.y + button_medium.height]):
            jogo.jogo(2)
            break#chama a função jogo com nivel 2

        if mouse.is_button_pressed(1) and mouse.is_over_area([button_hard.x, button_hard.y],
                                                             [button_hard.x + button_hard.width,
                                                              button_hard.y + button_hard.height]):
            jogo.jogo(3)
            break   #chama a função jogo com nivel 3
        # Atualização da aba de DIFICULDADE
        janela_dificuldade.update()