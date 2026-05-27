#trabalho p2 lucas kloss

print("Olá, seja bem-vindo a: Caverna O Jogo\n\nEscolha seu modo de jogo")
print("1 - Fácil\n2 - Médio\n3 - Difícil\n")

while True:
    modo_selecionado = int(input("Digite o número referente: "))

    if modo_selecionado in [1, 2, 3]:
        break
    else:
        print("Modo inválido. Tente novamente.")

modo1 = "Fácil"
modo2 = "Médio"
modo3 = "Difícil"

arma1 = "Espada"
arma2 = "Lança"
arma3 = "Pistola"

arma_selecionada = [arma1, arma2, arma3]
modo_jogo = [modo1, modo2, modo3]

if modo_selecionado == 1:
    print(f"\nVocê escolheu modo {modo1}. Se divirta!\n")
    print("Escolha sua arma!\n1 - Espada\n2 - Lança\n3 - Pistola")

    while True:
        arma_selecionada = int(input("Digite referente a arma: "))

        if arma_selecionada in [1, 2, 3]:
            break
        else:
            print("Arma inválida. Tente novamente.")

    if arma_selecionada == 1:
        print(f"Você escolheu: {arma1}\n")
    elif arma_selecionada == 2:
        print(f"Você escolheu: {arma2}\n")
    elif arma_selecionada == 3:
        print(f"Você escolheu: {arma3}\n")

    # background
    print("Você acorda perto de uma caverna.\n")
    print("Escolha sua ação: \n1 - Entrar na caverna\n2 - Se afastar\n")

    opcao1 = "Entrar na caverna"
    opcao2 = "Fugir"

    while True:
        opcao_selecionada1 = int(input("Digite referente a opção: "))

        if opcao_selecionada1 in [1, 2]:
            break
        else:
            print("Opção inválida.")

    if opcao_selecionada1 == 1:
        print("Você entrou na caverna e foi morto por um monstro!\nFim.")
    elif opcao_selecionada1 == 2:
        print("Você se afastou da caverna e sobreviveu!\nFim.")

elif modo_selecionado == 2:
    print(f"Você escolheu {modo2}. Se divirta\n")
    print("Escolha sua arma!\n1 - Espada\n2 - Lança\n3 - Pistola")

    while True:
        arma_selecionada = int(input("Digite referente a arma: "))

        if arma_selecionada in [1, 2, 3]:
            break
        else:
            print("Arma inválida. Tente novamente.")

    if arma_selecionada == 1:
        print(f"Você escolheu: {arma1}\n")
    elif arma_selecionada == 2:
        print(f"Você escolheu: {arma2}\n")
    elif arma_selecionada == 3:
        print(f"Você escolheu: {arma3}\n")

        # background
    print("Você está na porta de uma caverna e escuta alguém chamar seu nome.\n")
    print("Escolha sua ação:\n1 - Entrar e explorar a caverna\n2 - Correr para fora da caverna\n")

    opcao1 = "Explorar a caverna"
    opcao2 = "Correr"

    while True:
        opcao_selecionada2 = int(input("Digite referente a opção: "))

        if opcao_selecionada2 in [1, 2]:
            break
        else:
            print("Opção inválida. Tente novamente.")

    if opcao_selecionada2 == 1:
        print(f"Você escolheu: {opcao1}\n")
        print("Você entrou na caverna e encontrou um tesouro escondido!\nFim.")
    
    elif opcao_selecionada2 == 2:
        print(f"Você escolheu: {opcao2}\n")
        print("Você tentou fugir, mas foi surpreendido por monstros e morreu!\nFim.")

elif modo_selecionado == 3:
    print(f"Você escolheu {modo3}. Se divirta\n")
    print("Escolha sua arma!\n1 - Espada\n2 - Lança\n3 - Pistola")

    while True:
        arma_selecionada = int(input("Digite referente a arma: "))

        if arma_selecionada in [1, 2, 3]:
            break
        else:
            print("Arma inválida. Tente novamente.")

    if arma_selecionada == 1:
        print(f"Você escolheu: {arma1}\n")
    elif arma_selecionada == 2:
        print(f"Você escolheu: {arma2}\n")
    elif arma_selecionada == 3:
        print(f"Você escolheu: {arma3}\n")

    # background
    print("Você acorda em uma caverna e agora precisa lutar contra um monstro para fugir.")
    print("Escolha sua ação: \n1 - Fugir\n2 - Lutar")

    opcao1 = "Fugir"
    opcao2 = "Lutar"

    while True:
        opcao_selecionada = int(input("Escolha: "))

        if opcao_selecionada in [1, 2]:
            break
        else:
            print("Opção inválida")

    if opcao_selecionada == 1:
        print(f"Você escolheu {opcao1}\n")
        print("Você tentou fugir do monstro, mas foi surpreendido por lobos... Você morreu.\nFim.")
    elif opcao_selecionada == 2:
        print(f"Você escolheu {opcao2}\n")
        print("Você lutou e venceu o monstro!\nFim.")

# kloss 27.05.2026