import requests
saudacao=input('Olá, seja bem vindo a nossa pagina de pedidos.Espero que tenha a melhor experiencia enquanto cliente.Caso queira continuar,digite ENTER')

option = input('escolha a opção 1 para adicionar, 2 para deletar e 3 para alterar:')

if option =='1':
    for item in option:
     prato=input('digite o que deseja para prato:')
    sobremesa=input('digite o que deseja para sobremesa:')
    mesa=input('escolha sua mesa:')
    bebidas=input('escolha a sua bebida:')

    pedido={
        'prato':'prato',
        'sobremesa':'sobremesa',
        'mesa':'mesa',
        'bebidas':'bebidas'
    }
        
    # confirmacao=input('tudo certo ou deseja alterar algo?')
    # if confirmacao=='certo':
    #         print('ok, agradecemos e informamos que seu pedido ja foi enviado!')
    #         requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)
    # elif confirmacao=='alterar':
    #         print('escreva o que deseja alterar.(prato,bebida,mesa)')
    #         requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)
    #         print(pedido)


elif option== '2':
  option=input('digite seu id para deletar')
  dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante').json()
  for item in dados:
        print(item.get('id'))
        pedido= item.get(pedido)
        requests.delete(f'https://68dea903898434f413559792.mockapi.io/Restaurante'/id)
else:
  option=='3'
pedido={
      'prato':'prato',
        'sobremesa':'sobremesa',
        'mesa':'mesa',
        'bebidas':'bebidas'
}
confirmacao=input('tudo certo ou deseja alterar algo?')
if confirmacao=='certo':
            print('ok, agradecemos e informamos que seu pedido ja foi enviado!')
            requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)
elif confirmacao=='alterar':
            print('escreva o que deseja alterar.(prato,bebida,mesa)')
            requests.post('https://68dea903898434f413559792.mockapi.io/Restaurante',pedido)
            print(pedido)
