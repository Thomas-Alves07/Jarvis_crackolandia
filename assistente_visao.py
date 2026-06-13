import pyautogui
import base64
import requests
import io

# Função para capturar screenshot e analisar com Ollama
def analisar_screenshot():
    try:
        # Capturando screenshot
        print("Capturando screenshot...")
        screenshot = pyautogui.screenshot()
        
        # Convertendo para base64
        buffer = io.BytesIO()
        screenshot.save(buffer, format='PNG')
        img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        
        # Preparando payload para API do Ollama
        url = 'http://localhost:11435/api/generate'
        payload = {
            "model": "llava",
            "prompt": "Analise esta imagem e descreva o que você vê.",  # Prompt para análise visual
            "images": [img_base64],
            "stream": False  # Desabilitando stream para resposta completa
        }
        
        # Enviando para análise
        print("Enviando imagem para análise no Ollama...")
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            resultado = response.json()
            print("Análise recebida:")
            print(resultado.get('response', 'Nenhuma resposta recebida.'))
        else:
            print(f"Erro na API: {response.status_code} - {response.text}")
    
    except Exception as e:
        print(f"Erro durante o processo: {str(e)}")

# Executando a função
if __name__ == "__main__":
    analisar_screenshot()