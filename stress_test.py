import requests
import concurrent.futures
import time

url = "https://<url-do-painel>"

def fazer_requisicao():
    start = time.time()
    try:
        response = requests.get(url)
        end = time.time()
        return response.status_code, end - start 
    except requests.exceptions.RequestException as e:
        return None, None

def teste_estresse(concorrentes=100, requisicoes=10000):
    tempos_resposta = []
    status_codes = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=concorrentes) as executor:
        futures = [executor.submit(fazer_requisicao) for _ in range(requisicoes)]
        for future in concurrent.futures.as_completed(futures):
            status, tempo = future.result()
            if status is not None:
                status_codes.append(status)
                tempos_resposta.append(tempo)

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
teste_estresse(concorrentes=300, requisicoes=1000)
fim = time.time()

print(f"Teste de estresse finalizado em {fim - inicio:.2f} segundos.")
