import requests
import concurrent.futures
import time
import random
import json
url = "http://<api>/measurements"

# Função para gerar o payload aleatório
def gerar_payload():
    device_ids = ["mod1", "mod2", "mod3"]
    device_id = random.choice(device_ids)
    # Gerando valores aleatórios
    max_temp = random.randint(20, 100)  
    med_temp = random.randint(15, 99)  
    battery = random.randint(0, 100)  
    payload = {
        "device_id": device_id,
        "max_temp": max_temp,
        "med_temp": med_temp,
        "battery": battery
    }

    return payload

# Função para realizar uma requisição POST com o payload gerado
def fazer_requisicao():
    payload = gerar_payload()
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        tempo_resposta = response.elapsed.total_seconds()
        print(f"Status Code: {response.status_code}, Tempo: {tempo_resposta:.2f} segundos")
        return response.status_code, tempo_resposta
    except requests.exceptions.RequestException as e:
        print(f"Erro: {e}")
        return None, None

# Função para fazer o teste de estresse
def teste_estresse(usuarios=10, requisicoes=100):
    tempos_resposta = []
    status_codes = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=usuarios) as executor:
        futures = [executor.submit(fazer_requisicao) for _ in range(requisicoes)]
        for future in concurrent.futures.as_completed(futures):
            status, tempo = future.result()
            if status is not None:
                status_codes.append(status)
                tempos_resposta.append(tempo)

    # Cálculo das métricas
    total_requisicoes = len(tempos_resposta)
    if total_requisicoes == 0:
        print("Nenhuma requisição bem-sucedida.")
        return

    tempo_medio = sum(tempos_resposta) / total_requisicoes
    taxa_sucesso = status_codes.count(200) / total_requisicoes * 100
    erro_500 = status_codes.count(500) / total_requisicoes * 100

    print(f"Total de requisições: {total_requisicoes}")
    print(f"Tempo médio de resposta: {tempo_medio:.2f} segundos")
    print(f"Taxa de sucesso: {taxa_sucesso:.2f}%")
    print(f"Erros 500: {erro_500:.2f}%")

# Parâmetros do teste
inicio = time.time()
teste_estresse(usuarios=50, requisicoes=500)
fim = time.time()

print(f"Teste de estresse finalizado em {fim - inicio:.2f} segundos.")
