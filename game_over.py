from PPlay.gameimage import GameImage
from PPlay.keyboard import *
from PPlay.window import *
from ranking import *
from datetime import datetime



def game_over(pontos):
    janela_jogo = Window(900, 700)
    janela_jogo.set_title("GAME OVER")
    janela_jogo.set_background_color([0, 0, 0])
    keyboard = janela_jogo.get_keyboard()
    background = GameImage("imagens/game_over-removebg-preview.png")
    background.x = 300
    background.y = 200
    leu = False

    while True:
        # Pergunta pelo nome do jogador no terminal
        if not leu:
            nome = input("Digite seu nome para salvar no ranking: ")
            with open("ranking.txt", "a") as arquivo:
                data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                arquivo.write(f"{nome},{pontos},{data}\n")
            print("Pontuação salva no ranking!")
            leu = True


        if keyboard.key_pressed("ESC"):
            break

        background.draw()
        janela_jogo.update()