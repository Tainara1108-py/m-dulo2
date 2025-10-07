import webbrowser
import urllib.parse

def coletar_pedidos():
    prato = input("Digite o prato principal: ")
    sobremesa = input("Digite a sobremesa: ")
    bebida = input("Digite a bebida: ")
    mesa = input("Digite o número da mesa: ")

    parametros = {
        "prato": prato,
        "sobremesa": sobremesa,
        "bebida": bebida,
        "mesa": mesa
    }

  
    query_string = urllib.parse.urlencode(parametros)

   
    base_url = "('https://68dea903898434f413559792.mockapi.io/Restaurante/')"

    
    url_final = f"{base_url}?{query_string}"

    print("\nAbrindo o link do pedido no navegador...")
    webbrowser.open(url_final)


coletar_pedidos()
