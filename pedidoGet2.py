import requests
cep=input('olá, poderia digitar o seu CEP?')
print(cep)
dados=requests.get(f'https://viacep.com.br/ws/{cep}/json/')



# print('status',dados.status_code)


# cep = dados.json().get('cep')
# rua =dados.json().get('logradouro')
# bairro =dados.json().get('bairro')

# print(cep,rua,bairro)


