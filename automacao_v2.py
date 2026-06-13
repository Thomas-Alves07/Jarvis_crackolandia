import pyautogui
import requests
import json
import time
from PIL import ImageGrab
import pytesseract

# Configurações
OLLAMA_URL = 'http://localhost:11435/api/generate'
MODEL = 'mistral'
MAX_RETRIES = 3
RETRY_DELAY = 2  # segundos

# Função para capturar screenshot e extrair texto via OCR
def capturar_e_extrair_texto():
    # Captura screenshot
    screenshot = ImageGrab.grab()
    # Extrai texto usando OCR
    texto = pytesseract.image_to_string(screenshot)
    return texto

# Função para verificar se Ollama está rodando
def verificar_ollama():
    try:
        response = requests.get('http://localhost:11435/api/tags')
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

# Função para enviar prompt para Ollama e obter resposta
def enviar_para_ollama(prompt, retries=MAX_RETRIES):
    for attempt in range(retries):
        try:
            data = {
                'model': MODEL,
                'prompt': prompt,
                'stream': False
            }
            response = requests.post(OLLAMA_URL, json=data)
            if response.status_code == 200:
                return response.json()['response']
            elif response.status_code == 404:
                print('Erro 404: Modelo ou endpoint não encontrado.')
                return None
            else:
                print(f'Erro HTTP {response.status_code}: {response.text}')
        except requests.exceptions.RequestException as e:
            print(f'Erro de conexão: {e}')
        if attempt < retries - 1:
            print(f'Retentando em {RETRY_DELAY} segundos...')
            time.sleep(RETRY_DELAY)
    return None

# Função para executar comandos de automação
def executar_comandos(comandos):
    for cmd in comandos:
        if cmd['type'] == 'click':
            pyautogui.click(cmd['x'], cmd['y'])
            time.sleep(0.5)  # Pequena pausa entre ações
        elif cmd['type'] == 'type':
            pyautogui.typewrite(cmd['text'])
            time.sleep(0.5)
        # Adicione mais tipos de comando conforme necessário

# Script principal
def main():
    # Verifica se Ollama está rodando
    if not verificar_ollama():
        print('Ollama não está rodando. Inicie o Ollama primeiro.')
        return

    # Captura screenshot e extrai texto
    texto_screenshot = capturar_e_extrair_texto()
    print('Texto extraído do screenshot:', texto_screenshot)

    # Cria prompt simples para Ollama
    prompt = f'Baseado no texto extraído da tela: "{texto_screenshot}". Gere comandos de automação em JSON. Exemplo: {{"actions": [{{"type": "click", "x": 100, "y": 200}}]}}'

    # Envia para Ollama
    resposta = enviar_para_ollama(prompt)
    if resposta is None:
        print('Falha ao obter resposta do Ollama.')
        return

    # Tenta parsear JSON
    try:
        comandos = json.loads(resposta)
        print('Comandos recebidos:', comandos)
    except json.JSONDecodeError:
        print('Erro ao parsear JSON da resposta.')
        return

    # Confirmação antes de executar
    confirmacao = input('Deseja executar os comandos? (s/n): ')
    if confirmacao.lower() != 's':
        print('Execução cancelada.')
        return

    # Executa comandos
    executar_comandos(comandos['actions'])
    print('Comandos executados com sucesso.')

if __name__ == '__main__':
    main()