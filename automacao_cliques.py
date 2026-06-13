import pyautogui
import requests
import json
import time
import base64
from io import BytesIO
from PIL import Image

# Adicione esta linha no início do script

pyautogui.FAILSAFE = True  # Mova o mouse para canto superior esquerdo para parar

# Função para capturar screenshot
def capturar_screenshot():
    try:
        screenshot = pyautogui.screenshot()
        buffer = BytesIO()
        screenshot.save(buffer, format='PNG')
        img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        return img_base64
    except Exception as e:
        print(f"Erro ao capturar screenshot: {e}")
        return None

# Função para enviar screenshot para Ollama e obter comandos
def obter_comandos_ollama(img_base64):
    try:
        url = 'http://localhost:11435/api/generate'  # Assumindo API local do Ollama
        prompt = f"Analise esta screenshot em base64: {img_base64}. Forneça comandos de automação em formato JSON, como uma lista de objetos com 'action' (click, type, press, wait, moveTo) e parâmetros apropriados (ex: x, y para click; text para type; key para press; seconds para wait)."
        data = {
            'model': 'llama3.2-vision',  # Ajuste conforme o modelo usado
            'prompt': prompt,
            'stream': False
        }
        response = requests.post(url, json=data)
        if response.status_code == 200:
            resposta = response.json()
            comandos_json = resposta.get('response', '')
            return json.loads(comandos_json)
        else:
            print(f"Erro na resposta do Ollama: {response.status_code}")
            return None
    except Exception as e:
        print(f"Erro ao comunicar com Ollama: {e}")
        return None

# Função para executar comandos
def executar_comandos(comandos):
    try:
        for cmd in comandos:
            action = cmd.get('action')
            if action == 'click':
                x, y = cmd.get('x'), cmd.get('y')
                pyautogui.click(x, y)
            elif action == 'type':
                texto = cmd.get('text')
                pyautogui.typewrite(texto)
            elif action == 'press':
                tecla = cmd.get('key')
                pyautogui.press(tecla)
            elif action == 'wait':
                segundos = cmd.get('seconds')
                time.sleep(segundos)
            elif action == 'moveTo':
                x, y = cmd.get('x'), cmd.get('y')
                pyautogui.moveTo(x, y)
            else:
                print(f"Comando desconhecido: {action}")
    except Exception as e:
        print(f"Erro ao executar comando: {e}")

# Função principal
def main():
    # Capturar screenshot
    img_base64 = capturar_screenshot()
    if not img_base64:
        return

    # Obter comandos do Ollama
    comandos = obter_comandos_ollama(img_base64)
    if not comandos:
        return

    # Confirmar execução
    print("Comandos recebidos:", json.dumps(comandos, indent=2))
    confirmacao = input("Deseja executar estes comandos? (s/n): ")
    if confirmacao.lower() != 's':
        print("Execução cancelada.")
        return

    # Executar comandos
    executar_comandos(comandos)
    print("Comandos executados com sucesso.")

if __name__ == "__main__":
    main()


