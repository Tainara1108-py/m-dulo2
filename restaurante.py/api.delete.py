import requests
dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')
result=dados.json()
for item in result:
 id=item.get('id')
 prato= item.get('prato')
 

 if prato == 'pizza':
  print('prato indisponivel no momento')
  requests.delete(f'https://68dea903898434f413559792.mockapi.io/Restaurante'/id)



      
