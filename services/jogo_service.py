import json
from models.jogo import Jogo

CAMINHO = "data/jogos.json"


def carregar_jogos():
    jogos = []
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        for dado in dados:
            jogo = Jogo.de_dict(dado)
            jogos.append(jogo)
            # TODO: transformar em objetos
    except:
        pass
    return jogos

def salvar_jogos(lista_jogos):
    dados = []
    
    for jogo in lista_jogos:
        dados.append(jogo.para_dict())
    with open(CAMINHO, "w") as arquivo:
        json.dump(dados, arquivo, indent = 4)
    # TODO: converter lista para dicionário

