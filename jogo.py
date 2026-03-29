from PPlay.window import *
from PPlay.keyboard import *
from PPlay.mouse import *
from PPlay.gameimage import *
from PPlay.sprite import *
from game_over import *

from dificuldade import dificuldade
import  random


# Função para criar os monstros (fora do loop do jogo)
def cria_monstro(linha, coluna):
    enemy = []
    for i in range(linha):
        linhas = []
        for j in range(coluna):
            monstro = Sprite("ESOL/imagens/monstro.png")
            monstro.x = j * monstro.width + monstro.width / 2  # define a posição inicial de cada monstro
            monstro.y = i * monstro.height + monstro.height / 2  # define a posição inicial de cada monstro
            linhas.append(monstro)
        enemy.append(linhas)
    return enemy


# Função para desenhar os monstros
def desenha_enemy(monstros):
    for i in range(len(monstros)):
        for j in range(len(monstros[i])):
            if monstros[i][j] != 0:
                monstros[i][j].draw()


# Função para verificar quais tiros podem colidir com os montros
def tiros_in_rota(tiros, inimigos):
    tiros_validos = []
    # Verifica se há inimigos válidos antes de calcular os limites
    if not inimigos or not inimigos[0]:
        return tiros_validos  # Retorna vazio se não houver inimigos
    # Determina a área ocupada pelos inimigos (somente monstros existentes)
    monstros_ativos = []
    for linha in inimigos:
        for monstro in linha:
            if monstro != 0:
                monstros_ativos.append(monstro)
    if not monstros_ativos:
        return tiros_validos  # Retorna vazio se não houver monstros ativos
    min_x = float('inf')
    max_x = float('-inf')
    min_y = float('inf')
    max_y = float('-inf')
    for monstro in monstros_ativos:
        if monstro.x < min_x:
            min_x = monstro.x
        if monstro.x + monstro.width > max_x:
            max_x = monstro.x + monstro.width
        if monstro.y < min_y:
            min_y = monstro.y
        if monstro.y + monstro.height > max_y:
            max_y = monstro.y + monstro.height
    # Filtra os tiros que estão dentro da área ocupada pelos inimigos
    for b in tiros:
        if min_x <= b.x <= max_x and min_y <= b.y <= max_y:
            tiros_validos.append(b)
    return tiros_validos


def tiroInimigoInRota(enemy_bullets, nave):
    tiros_em_rota = []

    # Calcula os limites da nave
    nave_x_min = nave.x
    nave_x_max = nave.x + nave.width
    nave_y_min = nave.y
    nave_y_max = nave.y + nave.height

    # Verifica se cada tiro está dentro dos limites da nave
    for tiro in enemy_bullets:
        tiro_x_min = tiro.x
        tiro_x_max = tiro.x + tiro.width
        tiro_y_min = tiro.y
        tiro_y_max = tiro.y + tiro.height

        # Verifica se há interseção entre o tiro e a nave
        if (nave_x_min < tiro_x_max and nave_x_max > tiro_x_min and
                nave_y_min < tiro_y_max and nave_y_max > tiro_y_min):
            tiros_em_rota.append(tiro)

    return tiros_em_rota

    # Função para movimentação dos monstros

#movimenta inimigos
def movimentacao_inimigos(monstros, nivel, direita, janela_jogo, nave):
    movimentacao = True  # Variável para indicar se o jogo continua
    velocidade = (200 + (nivel - 1) * 50) * janela_jogo.delta_time()
    linhas = len(monstros)
    colunas = len(monstros[0]) if linhas > 0 else 0  # Número de colunas baseado na primeira linha

    # Movimento para a direita
    if direita:
        for linha in monstros:
            for monstro in linha:
                if monstro != 0:  # Apenas monstros ativos são movimentados
                    monstro.x += velocidade

        # Verifica se algum monstro bateu na parede direita
        for linha in monstros:
            for monstro in linha[::-1]:  # Varre de trás para frente
                if monstro != 0 and monstro.x + monstro.width >= janela_jogo.width:
                    direita = False  # Inverte a direção do movimento
                    # Reposiciona os monstros à direita da tela e move para baixo
                    for i in range(linhas):
                        for j in range(colunas):
                            monstro = monstros[i][j]
                            if monstro != 0:
                                monstro.x = janela_jogo.width - ((colunas - j) * monstro.width) - monstro.width / 2
                                monstro.y += monstro.height  # Move para baixo
                                # Se o monstro atinge a altura da nave, o jogo termina
                                if monstro.y + monstro.height >= nave.y:
                                    movimentacao = False
                    break
            if not direita:
                break

    # Movimento para a esquerda
    else:
        for linha in monstros:
            for monstro in linha:
                if monstro != 0:  # Apenas monstros ativos são movimentados
                    monstro.x -= velocidade

        # Verifica se algum monstro bateu na parede esquerda
        for linha in monstros:
            for monstro in linha:
                if monstro != 0 and monstro.x <= 0:
                    direita = True  # Inverte a direção do movimento
                    # Reposiciona os monstros à esquerda da tela e move para baixo
                    for i in range(linhas):
                        for j in range(colunas):
                            monstro = monstros[i][j]
                            if monstro != 0:
                                monstro.x = j * monstro.width + monstro.width / 2
                                monstro.y += monstro.height  # Move para baixo
                                # Se o monstro atinge a altura da nave, o jogo termina
                                if monstro.y + monstro.height >= nave.y:
                                    movimentacao = False
                    break
            if direita:
                break

    return direita, movimentacao  # Retorna a direção atualizada e se o jogo deve continuar




# Função para criar vetor de tiros inimigos
def tiro_inimigo(enemy_bullets, monstros, l, c, recarga_inimigo, monstros_mortos, nivel):
    n, m = random.randint(0, l - 1), random.randint(0, c - 1)
    if (monstros[n][m] != 0):
        tiro = Sprite("ESOL/imagens/tiro_inimigo.png")
        tiro.x = monstros[n][m].x
        tiro.y = monstros[n][m].y
        enemy_bullets.append(tiro)
        recarga_inimigo = 1 - (nivel - 1) * 0.1 - random.randint(0, 1) / 10 - monstros_mortos / 86
        return enemy_bullets, recarga_inimigo
    else:
        return enemy_bullets, recarga_inimigo


# Função para mover inimigos
def move_tiro_inimigo(enemy_bullets, janela_jogo):
    for t in enemy_bullets:
        t.y += 300 * janela_jogo.delta_time()
        if t.y > janela_jogo.height:
            enemy_bullets.remove(t)

# Definição da Função JOGO
def jogo(nivel): # A variável nível começa em 1 por padrão. Movimentação e recarga são alteradas pelo nível

    janela_jogo = Window(900, 700)
    janela_jogo.set_title("Space Invaders")
    janela_jogo.set_background_color([0, 0, 0])
    # Definição do cenário do JOGO
    background = GameImage("ESOL/imagens/Fundo Space Invaders.png")
    keyboard = janela_jogo.get_keyboard()
    mouse = janela_jogo.get_mouse()
    voltar = False
    velox = 500 - (nivel - 1) * 50  # No nível 1, velox = 500 No nível 2, velox = 450 No nível 3, velox = 400
    bullets = []
    enemy_bullets = []
    balas = []
    invencivel = False
    recarga = 0
    recarga_inimigo = 0
    l = 4  # linha da matriz
    c = 5 + nivel  # coluna
    direita = True
    movimentacao = True
    tempo = fps = 0
    nave = Sprite("ESOL/imagens/Nave.png")
    nave.x = janela_jogo.width / 2 - nave.width / 2
    nave.y = 630
    monstros_mortos = 0
    vidas = 3
    pontos = 0
    tempo_de_jogo = 0











    # Criação dos monstros (fora do loop)
    monstros = cria_monstro(l, c)

    fps_text = f"FPS: {fps}"
    pontos_text = f"pontos:  {pontos}"


    # GAME Loop do JOGO
    while True:

        delta_time = janela_jogo.delta_time()
        if tempo_de_jogo < 23:
            tempo_de_jogo += delta_time
        #Lógica e print do fps
        tempo += janela_jogo.delta_time()
        fps += 1
        if(tempo > 1):
            fps_text = f"FPS: {fps}"
            tempo = fps = 0

        # Condicional para Voltar à tela anterior
        if keyboard.key_pressed("esc"):
            voltar = True
        if voltar == True:
            voltar = False
            break

        # Controles da nave
        if keyboard.key_pressed("left") and nave.x > 0:
            nave.x -= velox * janela_jogo.delta_time()
        if keyboard.key_pressed("right") and nave.x < 800:
            nave.x += velox * janela_jogo.delta_time()

        # Mecânica de tiro
        if keyboard.key_pressed("space") and recarga < 0:
            tiro = Sprite("ESOL/imagens/tiro_inimigo.png")
            tiro.x = nave.x + nave.width / 2 - tiro.width / 2 # posiciona o tiro acima e no meio da nave
            tiro.y = nave.y
            bullets.append(tiro)
            recarga = 0.3 + (nivel - 1) * 0.1
        recarga -= janela_jogo.delta_time() # desincrementa o tempo de recarga


        # Desenhando elementos na Tela do JOGO
        background.draw()
        # Desenhando os monstros
        desenha_enemy(monstros)


        # Atualizar posição das balas
        for b in bullets:
            b.y -= 300 * janela_jogo.delta_time()  # faz as balas subirem
            if b.y < 0:
                bullets.remove(b)  # remove as balas que sumirem da tela

        tiros_validos = tiros_in_rota(bullets, monstros) # cria uma lista com tiros que podem colidir
        #chega a colisão e remove os tiros que colidirem
        for b in tiros_validos:  # Cria uma cópia segura
            for i in range(len(monstros)):
                for j in range(len(monstros[i])):
                    if monstros[i][j] != 0 and b.collided(monstros[i][j]):
                        monstros[i][j] = 0  # Destrói o monstro
                        monstros_mortos += 1
                        pontos += int(25 - tempo_de_jogo)
                        if monstros_mortos == l * c: #verfica se todos os montros morreram e incrementa a dificuldade
                            nivel += 1
                            monstros_mortos = 0
                            c = 5 + nivel
                            monstros = cria_monstro(l, c)
                            vidas = 3
                        if b in bullets:
                            bullets.remove(b)  # Remove a bala de forma segura
                        break

        tiros_inimigos_validos = tiroInimigoInRota(enemy_bullets, nave)
        # Remove tiros que saem da tela do vetor otimizado
        for a in tiros_inimigos_validos:
            if a.y > janela_jogo.height:
                tiros_inimigos_validos.remove(a)

        for t in tiros_inimigos_validos:
            if t.collided(nave) and not invencivel:
                invencivel = True
                vidas -= 1
                tempo_imortal = 2
        if vidas == 0 or not movimentacao:
            game_over(pontos)
            break

        # desenha as balas dentro do vetor
        for b in bullets:
            b.draw()

        if recarga_inimigo <= 0:
            enemy_bullets, recarga_inimigo = tiro_inimigo(enemy_bullets, monstros, l, c, recarga_inimigo, monstros_mortos, nivel)
        recarga_inimigo -= janela_jogo.delta_time()

        move_tiro_inimigo(enemy_bullets, janela_jogo)
        for t in enemy_bullets:
            t.draw()
        # Faz a nave piscar por 2s qundo o jogador é atingindo
        if invencivel:
            tempo_imortal -= janela_jogo.delta_time()
            if int(tempo_imortal * 4) % 2 == 0:  # Pisca a cada 0.25s
                nave.draw()
            if tempo_imortal <= 0:
                invencivel = False  # Fim da invencibilidade
        else:
            nave.draw()

        pontos_text = f"Pontos:  {pontos}"
        direita, movimentacao = movimentacao_inimigos(monstros, nivel, direita, janela_jogo, nave)
        janela_jogo.draw_text(fps_text, 10, 10, size=20, color=(255, 255, 255))
        janela_jogo.draw_text(pontos_text, 750, 10, size=20, color=(255, 255, 255))
        # Atualização da janela do JOGO
        janela_jogo.update()
