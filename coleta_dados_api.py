import requests



def enviar_arquivo():
    # Caminho do arquivo para upload
    caminho = 'C:\Users\geova\Pictures\RPG\123.txt'


    # Enviar arquivo
    requisicao = requests.post(url='https://upload.gofile.io/uploadFile', files={'file': open(caminho, 'rb')})
    saida_requisicao = requisicao.json()

    print(saida_requisicao)
    url = saida_requisicao['data'] ['link']
    print("Arquivo enviado. Link para acesso:", url)
