import requests
nome=input('digite seu nome')
restaurante=input('digite o seu pedido') 

for item in restaurante:
 prato=input('digite o que deseja para prato:')
 sobremesa=input('digite o que deseja para sobremesa:')
 mesa=input('escolha sua mesa:')
 bebidas=input('escolha a sua bebida:')

 pedido={
    'prato':prato,
    'sobremesa':sobremesa,
    'mesa':mesa,
    'bebidas':bebidas
 }
    
requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)


for item in restaurante:
   print(pedido)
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
dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')
result=dados.json()
for item in result:
 id=item.get('id')
 prato= item.get('prato')
 

 if prato == 'pizza':
  print('prato indisponivel no momento')
  requests.delete(f'https://68dea903898434f413559792.mockapi.io/Restaurante'/id)
