import requests
dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')

for item in dados:
    item.get('id')

    result=dados.json()
    print(result)

id=input('digite o numero do seu id para alterações')
prato=input('escolha seu prato 🍽️  :')
sobremesa=input('escolha sua sobremesa🍨 :')
mesa=input('escolha a mesa🪑  :')
bebidas=input('escolha sua bebida🍷 :')
NovoPedido={
    'prato':prato,
    'sobremesa':sobremesa,
    'mesa':mesa,
    'bebidas':bebidas
}
requests.put(f'https://68dea903898434f413559792.mockapi.io/Restaurante/{id}',NovoPedido)




