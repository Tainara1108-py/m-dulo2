import requests
dados= requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')
result=dados.json()

for item in result:
    print(item.get('prato'))
    prato= item.get('prato')
    if 'pizza' in prato:
        print('infelizmente este prato esta indisponivel no momento ')
    else:
        print('')
