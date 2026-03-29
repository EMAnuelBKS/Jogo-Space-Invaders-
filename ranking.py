from PPlay.window import *
from PPlay.gameimage import *


def ranking():
    tela = Window(900, 600)
    tela.set_title("Ranking")
    teclado = tela.get_keyboard()

    records = []

    # Ler o arquivo e adicionar os registros na lista
    with open("ranking.txt", "r") as arquivo:
        linhas = arquivo.readlines()
    for linha in linhas:
        nome, pontos, data = linha.strip().split(",")
        records.append((nome, pontos, data))

    # Ordenar os registros usando laços
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            if records[i][1] < records[j][1]:  # Comparando pontos
                tmp = records[i]
                records[i] = records[j]
                records[j] = tmp

    # Exibir o ranking na tela
    top5 = records[:5]
    while True:
        tela.set_background_color([0, 0, 0])

        for i in range(len(top5)):
            record = top5[i]
            nome = record[0]
            pontos = record[1]
            data = record[2]
            tela.draw_text(f"{i + 1}. {nome} - {pontos} pontos - {data}",
                           50, 50 + i * 30, size=20, color=(255, 255, 255))

        if teclado.key_pressed("ESC"):
            break

        tela.update()
