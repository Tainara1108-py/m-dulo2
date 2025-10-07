import requests
pedido=requests.get('https://68dea903898434f413559792.mockapi.io/Restaurante')

print('status',pedido.status_code)


# prato = pedido.json().get('prato')
# sobremesa =pedido.json().get('sobremesa')
# mesa =pedido.json().get('mesa')
# bebida=pedido.json().get('bebida')
# id=pedido.json().get('id')

# print(prato,sobremesa,mesa,bebida,id)


result=pedido.json()
for item in result:
    print(item.get("prato"))
    print( item.get('sobremesa'))
    print(item.get('mesa'))
    print(item.get('bebidas'))
    print(item.get('id'))
    # prato = pedido.json().get('prato')
# sobremesa =pedido.json().get('sobremesa')
# mesa =pedido.json().get('mesa')
# bebida=pedido.json().get('bebida')
# id=pedido.json().get('id')

 
 