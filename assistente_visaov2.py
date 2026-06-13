import pyautogui
import requests
import os

# Função para capturar e salvar screenshot
def capturar_e_salvar_screenshot():
    try:
        # Captura a screenshot
        screenshot = pyautogui.screenshot()
        # Salva como PNG
        screenshot.save('screenshot.png')
        print('Screenshot capturado e salvo como screenshot.png')
        return True
    except Exception as e:
        print(f'Erro ao capturar ou salvar screenshot: {e}')
        return False

# Função para enviar prompt para Ollama e obter análise
def analisar_com_ollama():
    # Prompt de texto simples para análise da imagem salva
    prompt = 'Analise a captura de tela salva em screenshot.png e descreva o que você vê.'
    
    try:
        # Envia requisição para Ollama (usando apenas texto, sem base64)
        response = requests.post('http://localhost:11435/api/generate', json={
            'model': 'mistral',
            'prompt': prompt,
            'stream': False
        })
        
        if response.status_code == 200:
            data = response.json()
            analise = data.get('response', 'Nenhuma análise recebida.')
            print('Análise recebida do Ollama:')
            print(analise)
        else:
            print(f'Erro na requisição para Ollama: {response.status_code} - {response.text}')
    except Exception as e:
        print(f'Erro ao comunicar com Ollama: {e}')

# Execução principal
if __name__ == '__main__':
    if capturar_e_salvar_screenshot():
        analisar_com_ollama()
    else:
        print('Falha na captura de screenshot. Abortando análise.')