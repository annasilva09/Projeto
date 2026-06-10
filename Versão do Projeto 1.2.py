# Inicialização das listas de produtos e preços
produtos = []
precos = []


# 1. CREATE (Adicionar)
def adicionar(nome, preco):
    if(len(produtos) <= 19):
        produtos.append(nome)
        precos.append(preco)
        print(f" Produto '{nome}' (R$ {preco:.2f}) adicionado com sucesso!")
    else:
        print("Estoque cheio!, seu limite de estoque foi atingido.")

# 2. READ (Listar)
def listar_produtos():
    if not produtos:
        print("\nA lista de produtos está vazia.")
        return
 
    print("\n--- LISTA DE PRODUTOS ---")
    # Usando o tamanho da lista para percorrer os índices de 0 até o fim
    for i in range(len(produtos)):
        nome = produtos[i]
        preco = precos[i]
        print(f"{i + 1}. {nome} - R$ {preco:.2f}")
    print("-------------------------")
 
# 3. UPDATE (Atualizar)
def atualizar(nome_antigo, nome_novo, preco_novo):
    if nome_antigo in produtos:
        indice = produtos.index(nome_antigo)
        produtos[indice] = nome_novo
        precos[indice] = preco_novo
        print(f" Produto '{nome_antigo}' atualizado para '{nome_novo}' (R$ {preco_novo:.2f})!")
    else:
        print(f" Erro: Produto '{nome_antigo}' não encontrado.")
 
# 4. DELETE (Deletar)
def deletar_produto(nome):
    if nome in produtos:
        indice = produtos.index(nome)
        # Remove de ambas as listas usando o mesmo índice
        produtos.pop(indice)
        precos.pop(indice)
        print(f" Produto '{nome}' removido com sucesso!")
    else:
        print(f" Erro: Produto '{nome}' não encontrado.")
 
 
# --- MENU DE CONTROLE PRINCIPAL ---
 
while True:
    print("\n=== SISTEMA DE GERENCIAMENTO DE PRODUTOS ===")
    print("1. Adicionar Produto")
    print("2. Listar Produtos")
    print("3. Atualizar Produto e Preço")
    print("4. Deletar Produto")
    print("5. Sair")
    print("============================================")
    opcao = input("Escolha uma opção: ")
 
    match opcao:
        case "1":
            print("Seu limite de estoque é de até 20 produtos")
            nome = input("Digite o nome do produto a adicionar: ")
            if nome:
                 preco = float(input("Digite o preço do produto (substituindo a vírgula por .): R$ "))
                 adicionar(nome, preco)
            else:
                print("O nome do produto não pode ser vazio.")

        case "2":
                listar_produtos()

        case "3":
            antigo = input("Digite o nome do produto que deseja atualizar: ")
            if antigo in produtos:
                novo = input("Digite o mesmo ou o novo nome para o produto: ")
                if novo:
                    preco_novo = float(input("Digite o novo preço para o produto: R$ "))
                    atualizar(antigo, novo, preco_novo)
                else:
                    print("O novo nome não pode ser vazio.")
            else:
                print(f" Erro: Produto '{antigo}' não encontrado.")

        case "4":
            nome = input("Digite o nome do produto a ser deletado: ")
            if nome:
                deletar_produto(nome)
            else:
                print("O nome do produto não pode ser vazio.")
        
        case "5":
            print("\nSaindo do sistema... Até logo!")
            break  # Encerra o loop while e finaliza o programa

        case _:
            print("Opção inválida")