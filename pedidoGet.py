import requests

dados=requests.get('https://viacep.com.br/ws/01001000/json/')

print(dados.json())

print(dados.json().get('logradouro'))

print(dados.json())
result=dados.json()
for item in result:
    print(item.get("prato"))