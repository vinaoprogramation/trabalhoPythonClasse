# Arquivo principal do sistema

from models.jogo import Jogo
from services.jogo_service import carregar_jogos, salvar_jogos

jogos = carregar_jogos()

print("==========================================================================================================================================")
print("SISTEMA DE jogos")
print("==========================================================================================================================================")

print("Categoria padrão: ", Jogo.categoria_padrao())
while True:
    print("\nMenu")
    print("1 - Adicionar jogos")
    print("2 - Listar jogos")
    print("3 - Alterar jogos")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

# Cadastrar Jogo

    if opcao == "1":
        print("\nCadastro de Jogo")

        nome = input("Nome: ")
        genero = input("Gênero: ")
        ano = input("Ano: ")

        jogo = Jogo(nome, genero, ano)
        jogos.append(jogo)
        salvar_jogos(jogos)

        print("Jogo cadastrado")

    elif opcao == "2":
        print("\nLista de jogos")
        if len(jogos) == 0:
            print("Não há nenhum jogo cadastrado")
        else:
            for i, jogo in enumerate(jogos):
                print("\nJogo:", i+1)
                Jogo.exibir(jogo)


    elif opcao == "3":
        for i, jogo in enumerate(jogos):
            print(i+1, '-', jogo.nome)
        pos = (int(input("Escolha o número do jogo: ")) - 1)
        novo = input("Novo nome: ")
        jogos[pos].nome = novo
        salvar_jogos(jogos)

    elif opcao == "4":
        print("\nEncerrando Sistema...")
        break
    else:
        print("Opção inválida")