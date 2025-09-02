# Inicializa um dicionário vazio para armazenar os produtos
produtos = {}

# Pede ao usuário para inserir o nome e o preço de 5 produtos
for i in range(5):
    nome_produto = input(f"Digite o nome do produto {i + 1}: ")
    while True:
        try:
            preco_produto = float(input(f"Digite o preço de '{nome_produto}': R$ "))
            # Armazena o nome (chave) e o preço (valor) no dicionário
            produtos[nome_produto] = preco_produto
            break  # Sai do loop interno se o preço for válido
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

# Inicializa o total da compra em 0
total_compra = 0

# Itera sobre os valores (preços) do dicionário e soma-os
for preco in produtos.values():
    total_compra += preco

# Exibe o valor total da compra formatado com duas casas decimais
print(f"\nO valor total da compra é: R$ {total_compra:.2f}")