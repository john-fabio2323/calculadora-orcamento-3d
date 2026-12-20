# api_cotacao.py
import requests

def buscar_dolar():
    try:
        protocolo = "https://"
        sub = "api."
        dominio = "frankfurter.dev"
        caminho = "/v1/latest?from=USD&to=BRL"
        
        url = protocolo + sub + dominio + caminho
        resposta = requests.get(url, timeout=8)
        resposta.raise_for_status()
        dados = resposta.json()
        return float(dados["rates"]["BRL"])
    except Exception as erro:
        print("Erro ao buscar dólar:", erro)
        return None
