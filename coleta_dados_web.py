import requests
from bs4 import BeautifulSoup

url = 'https://wiki.python.org.br/AprendaMais'
# request. get = Buscar a URL adicionada.
requisicao = requests.get(url)
# BeautifulSoup serve para deixar os dados mai bonitos, moldado-os do jeito que quer que seja feito.
extracao = BeautifulSoup(requisicao.text, features = 'html.parser')

#  Exibir o texto
print(extracao.text.strip())

# Filtrar a exibição pela tag
for linha_texto in extracao.find_all('h1'):
       titulo = linha_texto.text.strip()
       print('Título: ', titulo)

# Contar a quantidadade de parágrafos

contar_titulos = 0
contar_paragrafos = 0

for linha_texto in extracao.find_all(['h1', 'p']):
    if linha_texto.name == 'h1':
        contar_titulos += 1 # contar_titulos = contar_titulos + 1
    elif linha_texto.name == 'p':
        contar_paragrafos += 1

print ('Quantidade total de títulos: ', contar_titulos)
print ('Quantidade  total de Parágrafos: ', contar_paragrafos)

# Exibir somente o texto das tags h1 e p
for linha_texto in extracao.find_all(['h1', 'p']):
    if linha_texto.name == 'h1':
        titulo = linha_texto.text.strip()
        print('Tírulo: \n', titulo)
    elif linha_texto.name == 'p':
        paragrafo = linha_texto.text.strip()
        print('Parágrafo: \n', paragrafo)


#   Exibir tags Aninhada
for titulo in extracao.find_all('h1'):
    print('\n Título: ', titulo.text.strip())
    for link in titulo.find_next_siblings('p'):
        for a in link.find_all('a', href=True):
         print('Texto link: ', a.text.strip(), ' | URL:', a["href"])