# Autor: Anthony Erick
# Projeto: Raspgem de dados 

# Importar bibliotecas
from bs4 import BeautifulSoup

# Abrir o arquivo HTML
with open('index.html', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
    
 # Leritura do HTML
site = BeautifulSoup(conteudo, 'html.parser')   
    
 # Buscar os cards da página
produtos = site.find_all('div', class_='card')

termo_busca = input("Digite o nome do produto que deseja buscar: ").strip().lower()

 # Loop para percorrer os produtos
for produto in produtos:
    nome = produto.find('h2', class_='nome').text.strip()
    preco = produto.find('div', class_='preco').text.strip()

    # Verifica se o termo que você digitou está dentro do nome do produto
    if termo_busca in nome.lower():
        print(f'Nome do produto: {nome}')
        print(f'Preço: {preco}')
        print('-------------------------------------------------')
        encontrou_produto = True

# Se o loop terminar e não achar nada, avisa o usuário
if not encontrou_produto:
    print(f'Nenhum produto encontrado com o termo: "{termo_busca}"')
    print('-------------------------------------------------')