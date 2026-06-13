import pyautogui
import base64
import requests
from PIL import Image
import io

def analisar_tela_com_ollama():
    try:
        screenshot = pyautogui.screenshot()
        buffer = io.BytesIO()
        screenshot.save(buffer, format='PNG')
        img_bytes = buffer.getvalue()
        img_base64 = base64.b64encode(img_bytes).decode('utf-8')
        
        url = 'http://localhost:11435/api/chat'
        payload = {
            'model': 'llava',
            'messages': [
                {
                    'role': 'user',
                    'content': 'Analise esta imagem da tela e descreva o que você vê.',
                    'images': [img_base64]
                }
            ],
            'stream': False
        }
        
        response = requests.post(url, json=payload)
        response.raise_for_status()
        resposta_ollama = response.json()['message']['content']
        
        print('Análise da tela:')
        print(resposta_ollama)
        
    except Exception as e:
        print(f'Erro: {e}')

if __name__ == '__main__':
    analisar_tela_com_ollama()