# Script em Python para capturar screenshot, enviar para análise no Ollama e exibir resultado
# Usa modelo 'llava' para análise de imagem, pois 'mistral' é apenas texto

import pyautogui
import requests
import base64
from io import BytesIO

# Função para capturar screenshot
def capturar_screenshot():
    try:
        # Captura a tela inteira
        screenshot = pyautogui.screenshot()
        # Converte para bytes
        buffer = BytesIO()
        screenshot.save(buffer, format='PNG')
        img_bytes = buffer.getvalue()
        # Codifica em base64
        img_base64 = base64.b64encode(img_bytes).decode('utf-8')
        return img_base64
    except Exception as e:
        print(f"Erro ao capturar screenshot: {e}")
        return None

# Função para enviar para Ollama e obter análise
def analisar_com_ollama(img_base64):
    try:
        url = "http://localhost:11435/api/generate"
        payload = {
            "model": "llava",  # Usando modelo de visão, pois mistral não suporta imagens
            "prompt": "Analise esta captura de tela e forneça uma descrição simples e análise do que está sendo exibido.",
            "images": [img_base64],
            "stream": False
        }
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get('response', 'Nenhuma resposta recebida.')
    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com Ollama: {e}")
        return None
    except Exception as e:
        print(f"Erro inesperado: {e}")
        return None

# Função principal
def main():
    # Confirmação antes de executar
    confirmacao = input("Deseja capturar um screenshot e enviá-lo para análise no Ollama? (s/n): ").strip().lower()
    if confirmacao != 's':
        print("Operação cancelada.")
        return
    
    # Captura screenshot
    print("Capturando screenshot...")
    img_base64 = capturar_screenshot()
    if img_base64 is None:
        return
    
    # Envia para análise
    print("Enviando para análise no Ollama...")
    analise = analisar_com_ollama(img_base64)
    if analise is None:
        return
    
    # Exibe resultado
    print("Análise recebida:")
    print(analise)

if __name__ == "__main__":
    main()