
import requests
dados=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')
result=dados.json()
for item in result:
 id=item.get('id')
 mesa= item.get('mesa')
 

 if mesa =='5':
  print('mesa sendo preparada para transferencia')

  requests.delete(f'https://68dea903898434f413559792.mockapi.io/Restaurante/{id}')



