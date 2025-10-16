import requests

# Solicita que o usuário digite o CPF
cpf = input('Digite seu CPF e acesse informações: ')

print(f'CPF digitado: {cpf}')

# Usa o CPF digitado na URL da requisição
url = f'https://h-apigateway.conectagov.np.estaleiro.serpro.gov.br/api-cpf-light/v2/consulta/cpf/{cpf}'
dados = requests.get(url)

print('Status da requisição:', dados.status_code)

if dados.status_code == 200:
    # Pega o valor do campo 'Nome' no JSON retornado
    nome = dados.json().get('Nome')
    print('Nome:', nome)
else:
    print('Erro ao consultar CPF.')
