import json
from datetime import datetime 
import os

# Dicionário que armazena os produtos e suas quantidades.
estoque = {}
# Lista que armazena o histórico das movimentações.
movimentacoes = []

def validar_input(mensagem):
    # Função que valida a entrada do usuário.
    # Aceita apenas números inteiros positivos.
    # É chamada para validar a quantidade de produto.
    
    while True:
        try: 
            valor = int(input(mensagem))
            if valor > 0:
                return valor
            else:
                print("O valor deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida. Digite apenas números inteiros positivos.")

def registrar_movimentacao(tipo, produto, quantidade, responsavel):
    # Função auxiliar para registrar movimentações no histórico.
    # Recebe tipo (entrada/saída), produto, quantidade e responsável.
    
    movimentacoes.append({
        "tipo": tipo,
        "produto": produto,
        "quantidade": quantidade,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "responsavel": responsavel
    })
    salvar_movimentacoes()  # Salva automaticamente após cada movimentação

def cadastrar_produto():
    # Função que cadastra um novo produto no estoque.
    # Não permite cadastrar o mesmo produto duas vezes.
    # Não permite que o nome do produto fique vazio.
    
    print("\n*** CADASTRAR PRODUTO ***")
    print("-" * 25)
    while True:
        try:
            produto = input("Digite o nome do produto: ").strip().lower()
            if not produto: 
                raise ValueError("O nome do produto não pode ser vazio. Tente novamente.")
            if produto in estoque:
                raise ValueError("Esse produto já foi cadastrado! Tente outro produto!")
            else:
                estoque[produto] = 0
                print(f"Produto {produto} cadastrado com sucesso!")
                salvar_estoque()# Salva automaticamente após cadastro.
                break
        except ValueError as e:
            print(f"{e}.")

def mostrar_estoque():
    # Exibe todos os produtos cadastrados no estoque e as suas quantidades.
    
    print("\n*** ESTOQUE ATUAL: ***")
    print("-" * 22)
    if not estoque:
        print("Nenhum produto cadastrado.")
        print("Por favor, comece cadastrando um produto.")
    else:
        for produto, qtd in sorted(estoque.items()):
            print(f"- {produto.title()}: {qtd}")

def abastecer_estoque():
    # Função para abastecer o estoque de um produto já cadastrado.
    # Mostra o estoque ao usuário antes da transação.
    # Valida a quantidade, para não aceitar valores desproporcionais.
    # Registra a movimentação com data, hora e pessoa responsável.
    # Repete até o usuário digitar uma entrada válida.
    while True:
        print("\n*** ABASTECER ESTOQUE ***")
        print("-" * 25)
        mostrar_estoque()
        try:
            produto = input("\nDigite o nome do produto que deseja abastecer: ").strip().lower()
            if not produto:
                raise ValueError("O nome do produto não pode ser vazio.")
            if produto not in estoque:
                print("Produto não cadastrado. Cadastre primeiro.")
                return  
            quantidade = validar_input("Digite a quantidade recebida: ")
            if quantidade > 10000:
                raise ValueError("Quantidade muito alta, verifique se está correta.")
            responsavel = input("Digite o responsável: ").strip().lower()
            if not responsavel:
                raise ValueError("O nome do responsável não pode ser vazio.")
            
            estoque[produto] += quantidade
            registrar_movimentacao("entrada", produto, quantidade, responsavel)
            salvar_estoque()  # Salva automaticamente após abastecimento
            print("Entrada registrada com sucesso!")
            break
        except ValueError as e:
            print(f"{e}.\nTente novamente.")
    
def retirar_estoque():
    # Função para retirar uma quantidade de um produto do estoque.
    # Mostra o estoque ao usuário antes da transação.
    # Valida se há quantidade suficiente para a retirada.
    # Registra as movimentações com data, hora e responsável.
    # Repete até o usuário digitar uma entrada válida.
    while True:
        print("\n*** RETIRAR DO ESTOQUE ***")
        print("-" * 26)
        mostrar_estoque()
        try:
            produto = input("\nDigite o nome do produto que deseja retirar: ").strip().lower()
            if not produto:
                raise ValueError("O nome do produto não pode ser vazio.")
            if produto not in estoque:
                print("Produto não cadastrado. Cadastre primeiro.")
                return
            quantidade = validar_input("Digite a quantidade a retirar: ")
            if estoque[produto] < quantidade:
                raise ValueError("Quantidade insuficiente no estoque.")
            responsavel = input("Digite o responsável: ").strip().lower()
            if not responsavel:
                raise ValueError("O nome do responsável não pode ser vazio.")
            
            estoque[produto] -= quantidade
            registrar_movimentacao("saida", produto, quantidade, responsavel)
            salvar_estoque()  # Salva automaticamente após retirada
            print("Saída registrada com sucesso!")
            break
        except ValueError as e:
            print(f"{e}.\n Tente novamente.")

def consultar_movimentacoes():
    # Função para exibir o histórico de todas as movimentações 
    # realizadas no estoque.
    
    print("\n*** HISTÓRICO DE MOVIMENTAÇÕES: ***")
    print("-" * 35)
    if not movimentacoes:
        print("Nenhuma movimentação registrada.")
    else:
        for m in movimentacoes:
            print(f"{m['data']} - {m['tipo']} de {m['quantidade']} {m['produto']} (Responsável: {m['responsavel']})")

def salvar_estoque():
    # Função para salvar os dados do estoque em um arquivo .json
    try:
        with open("data/estoque.json", "w", encoding="utf-8") as arquivo:
            json.dump(estoque, arquivo, ensure_ascii=False, indent=4)
        print("Estoque salvo com sucesso em estoque.json")
    except OSError as e:
        print(f"Erro ao salvar estoque.json: {e}")

def salvar_movimentacoes():
    # Função para salvar os dados das movimentações em um arquivo .json
    try:
        with open("data/movimentacoes.json", "w", encoding="utf-8") as arquivo:
            json.dump(movimentacoes, arquivo, ensure_ascii=False, indent=4)
        print("Movimentações salvas com sucesso em movimentacoes.json")
    except OSError as e:
        print(f"Erro ao salvar movimentacoes.json: {e}")

def carregar_dados():
    # Função para carregar os dados do estoque e movimentações
    # a partir dos arquivos JSON, caso existam.
    
    global estoque, movimentacoes
    # Carregar estoque
    if os.path.exists("data/estoque.json"):
        try:
            with open("data/estoque.json", "r", encoding="utf-8") as arquivo:
                estoque = json.load(arquivo)
            print("Estoque carregado do arquivo estoque.json")
        except json.JSONDecodeError:
            print("Erro: arquivo estoque.json corrompido. Iniciando estoque vazio.")
            estoque = {}
        except OSError as e:
            print(f"Erro ao acessar estoque.json: {e}. Iniciando estoque vazio.")
            estoque = {}
    else:
        print("Nenhum arquivo de estoque encontrado. Iniciando vazio...")
    
    # Carregar movimentações
    if os.path.exists("data/movimentacoes.json"):
        try:
            with open("data/movimentacoes.json", "r", encoding="utf-8") as arquivo:
                movimentacoes = json.load(arquivo)
            print("Movimentações carregadas do arquivo movimentacoes.json")
        except json.JSONDecodeError:
            print("Erro: arquivo movimentacoes.json corrompido. Iniciando histórico vazio.")
            movimentacoes = []
        except OSError as e:
            print(f"Erro ao acessar movimentacoes.json: {e}. Iniciando histórico vazio.")
            movimentacoes = []
    else:
        print("Nenhum arquivo de movimentações encontrado. Iniciando vazio...")

def resetar_dados():
    # Função para limpar todos os dados do estoque e movimentações.
    # Pergunta confirmação ao usuário antes de apagar.
    
    confirmacao = input("Tem certeza que deseja resetar todo o estoque e movimentações? (s/n): ").strip().lower()
    if confirmacao == "s":
        global estoque, movimentacoes
        estoque = {}
        movimentacoes = []
        try:
            if os.path.exists("data/estoque.json"):
                os.remove("data/estoque.json")
            if os.path.exists("data/movimentacoes.json"):
                os.remove("data/movimentacoes.json")
            # Salvar arquivos vazios para manter consistência
            salvar_estoque()
            salvar_movimentacoes()
            print("Todos os dados foram resetados com sucesso!")
        except OSError as e:
            print(f"Erro ao remover arquivos: {e}")
    else:
        print("Operação cancelada.")
    
def menu():
    # Menu principal do sistema que exibe as 
    # opções de ação disponíveis ao usuário.
    # O loop retorna ao menu após cada operação.
    if not estoque: 
        print("Aviso: Estoque vazio, cadastre um produto para começar.")

    while True:
        print("\n --- SISTEMA DE CONTROLE DE ESTOQUE ---")
        print("-" * 40)
        print("1 - Cadastrar produto")
        print("2 - Abastecer estoque")
        print("3 - Retirar do estoque")
        print("4 - Consultar estoque")
        print("5 - Consultar histórico de movimentações")
        print("6 - Resetar dados (Estoque e movimentações)")
        print("0 - Sair")

        try:
            opcao = input("Escolha uma opção: ")
            if opcao == "1":
                cadastrar_produto()
            elif opcao == "2":
                abastecer_estoque()
            elif opcao == "3":
                retirar_estoque()
            elif opcao == "4":
                mostrar_estoque()
            elif opcao == "5":
                consultar_movimentacoes()
            elif opcao == "6":
                resetar_dados()
            elif opcao == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro inesperado: {e}")

# Carregar os dados antes de iniciar o menu.
carregar_dados()
# Iniciar o menu principal
menu()
 