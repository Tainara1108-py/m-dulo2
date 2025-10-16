import requests

restaurante=input('lamentamos o transtorno na mesa 5, estamos transferindo seu pedido para a mesa 6...') 
dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')
result=dados.json()


for item in result:
    if item.get('mesa')=='mesa 5':

     pedido={
    'prato':item.get('prato'),
    'sobremesa':item.get('sobremesa'),
    'mesa':'6',
    'bebidas':item.get('bebidas')
        }
    requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)
