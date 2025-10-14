# teste_api_especifico.py
import requests
import json

def testar_api():
    base_url = "http://127.0.0.1:8000"
    
    print("🔍 Testando API...")
    
    # Teste 1: Verificar se o servidor responde
    try:
        response = requests.get(f"{base_url}/")
        print(f"Teste raiz (/): Status {response.status_code}")
        if response.status_code == 200:
            print(f"  Resposta: {response.json()}")
    except Exception as e:
        print(f"❌ Erro na rota raiz: {e}")
        return
    
    # Teste 2: Testar rota de documentação
    try:
        response = requests.get(f"{base_url}/docs")
        print(f"Documentação (/docs): Status {response.status_code}")
    except Exception as e:
        print(f"❌ Erro na documentação: {e}")
    
    # Teste 3: CEP que deu erro
    cep_teste = "32499899"
    try:
        response = requests.get(f"{base_url}/segmento/{cep_teste}")
        print(f"CEP {cep_teste}: Status {response.status_code}")
        if response.status_code == 200:
            print(f"  ✅ Sucesso: {response.json()}")
        else:
            print(f"  ❌ Erro: {response.text}")
    except Exception as e:
        print(f"❌ Erro na requisição: {e}")
    
    # Teste 4: CEPs de teste diversos
    ceps_teste = ["01310100", "12345678", "00000000", "99999999"]
    for cep in ceps_teste:
        try:
            response = requests.get(f"{base_url}/segmento/{cep}")
            print(f"CEP {cep}: Status {response.status_code}")
            if response.status_code == 200:
                print(f"  ✅ {response.json()}")
            elif response.status_code == 404:
                print(f"  ℹ️ CEP não encontrado")
            else:
                print(f"  ❌ {response.text}")
        except Exception as e:
            print(f"❌ Erro: {e}")

if __name__ == "__main__":
    testar_api()