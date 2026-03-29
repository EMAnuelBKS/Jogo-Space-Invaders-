import jogo
from jogo import *
from dificuldade import *
from ranking import *
from PPlay.window import *


# Definição da Função MENU
def menu():
    # Definição da Janela do MENU, seu título e tamanho
    window_menu = Window(900, 700)
    window_menu.set_title("MENU - Space Invanders")
    window_menu.set_background_color([0, 0, 0])

    # Definição da variável do Teclado e do Mouse
    teclado = Window.get_keyboard()
    mouse = Window.get_mouse()

    # Definição do Cenário e dos Botões do MENU com atribuição de imagens
    background = GameImage("ESOL/imagens/Fundo Space Invaders.png")
    button_play = GameImage("ESOL/imagens/botao.png")
    button_difficulty = GameImage("ESOL/imagens/botao.png")
    button_ranking = GameImage("ESOL/imagens/botao.png")
    button_close = GameImage("ESOL/imagens/botao.png")

    # Considerei que os botões apresentam a mesma largura(230) e altura(120).


    # Definição da posição dos botões
    # Posição(x,y) do Botão JOGAR
    button_play.x = window_menu.width / 2 - button_play.width / 2
    button_play.y = 100

    button_difficulty.x = window_menu.width / 2 - button_play.width / 2
    button_difficulty.y = button_play.y + 1.3 * button_difficulty.height

    button_ranking.x = window_menu.width / 2 - button_play.width / 2
    button_ranking.y = button_difficulty.y + 1.3 * button_ranking.height

    button_close.x = window_menu.width / 2 - button_play.width / 2
    button_close.y = button_ranking.y + 1.3 * button_close.height





    # Game loop janela Menu
    while True:
        # Verifica se o mouse está sobre cada botão e foi clicado, botão ranking não faz nada
        # Botão JOGAR
        if mouse.is_button_pressed(1) and mouse.is_over_area([button_play.x, button_play.y],
                                                             [button_play.x + button_play.width,
                                                              button_play.y + button_play.height]):
            jogo.jogo(1)


        # Botão DIFICULDADE
        if mouse.is_button_pressed(1) and mouse.is_over_area([button_difficulty.x, button_difficulty.y],
                                                             [button_difficulty.x + button_difficulty.width,
                                                              button_difficulty.y + button_difficulty.height]):
            dificuldade()

        # Botão FECHAR
        if mouse.is_button_pressed(1) and mouse.is_over_area([button_close.x, button_close.y],
                                                             [button_close.x + button_close.width,
                                                              button_close.y + button_close.height]):
            window_menu.close()

        # Botão RANKING
        if mouse.is_button_pressed(1) and mouse.is_over_area([button_ranking.x, button_ranking.y],
                                                             [button_ranking.x + button_ranking.width,
                                                              button_ranking.y + button_ranking.height]):
            ranking()

        # Desenhando elementos na Tela do MENU
        background.draw()
        button_play.draw()
        button_difficulty.draw()
        button_ranking.draw()
        button_close.draw()

        # Escrita de texto do título SPACE INVADERS (Tamanho 36, Azul, Negrito, Itálico)
        window_menu.draw_text("Space Invaders", window_menu.width / 2 - 100, 40, size=36, color="blue",
                              font_name="Arial", bold=True, italic=True)

        # Caso os botões não possuam texto usar esse código para escrever neles
        # Escrita de texto para o botão JOGAR (Tamanho 24, Branco, Negrito)
        window_menu.draw_text("JOGAR", window_menu.width / 2 - button_play.width / 7,
                              button_play.y + button_play.height / 3, size=24, color="white",
                              font_name="Arial", bold=True, italic=False)

        # Escrita de texto para o botão DIFICULDADE (Tamanho 24, Branco, Negrito)
        window_menu.draw_text("DIFICULDADE", button_difficulty.x + button_difficulty.width / 4.5 - 20,
                              button_difficulty.y + button_difficulty.height / 3, size=24, color="white",
                              font_name="Arial", bold=True, italic=False)

        # Escrita de texto para o botão RANKING (Tamanho 24, Branco, Negrito)
        window_menu.draw_text("RANKING", button_ranking.x + button_ranking.width / 3.2,
                              button_ranking.y + button_ranking.height / 3, size=24, color="white",
                              font_name="Arial", bold=True, italic=False)

        # Escrita de texto para o botão SAIR (Tamanho 24, Branco, Negrito)
        window_menu.draw_text("SAIR", button_close.x + button_close.width / 2.5,
                              button_close.y + button_close.height / 3, size=24, color="white",
                              font_name="Arial", bold=True, italic=False)


        ''' Observação sobre as Escritas de Texto:
        - Pelo fato das escritas de textos terem sido codificadas manualemnte e terem tamanhos de caracteres
        diferentes, essas escritas não estão alinhadas perfeitamente e as fórmulas de suas coordenadas X foram 
        feitas de forma dinâmica (através de várias tentativas) buscando um certo alinhamento.
    
        - A coordenada Y de todas as escritas de textos dos Botões seguiram o seguinte padrão:
            Botão.y + Botão.height / 3.
        '''

        window_menu.update()