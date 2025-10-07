import requests
nome=input('digite seu nome')
restaurante=input('digite o seu pedido') 

for item in restaurante:

 pedido={
    'prato':'',
    'sobremesa':'',
    'mesa':'',
    'bebidas':''
}
for item in restaurante:
   print(pedido)
   

 
requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)