import requests
import concurrent.futures
import time

grafana_url = "http://<url-do-painel>"

# Função para realizar a requisição
def acessar_pagina():
    try:
        response = requests.get(grafana_url)
        tempo_resposta = response.elapsed.total_seconds()
        print(f"Status Code: {response.status_code}, Tempo: {tempo_resposta:.2f} segundos")
        return response.status_code, tempo_resposta
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a página: {e}")
        return None, None

# Função para realizar o teste de sobrecarga
def teste_sobrecarga(concorrentes=100, requisicoes=1000):
    tempos_resposta = []
    status_codes = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=concorrentes) as executor:
        futures = [executor.submit(acessar_pagina) for _ in range(requisicoes)]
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
teste_sobrecarga(concorrentes=100, requisicoes=1000)
fim = time.time()

print(f"Teste de sobrecarga finalizado em {fim - inicio:.2f} segundos.")
