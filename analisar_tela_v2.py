import pyautogui
import pytesseract
import requests
from PIL import Image

# Configurar o caminho do Tesseract (ajuste se necessário)
pytesseract.pytesseract.tesseract_cmd = r'E:\Tesseract\tesseract.exe'  # Exemplo para Windows

# Função para capturar screenshot
def capturar_screenshot():
    # Captura a tela inteira
    screenshot = pyautogui.screenshot()
    # Salva temporariamente
    screenshot.save('screenshot.png')
    return 'screenshot.png'

# Função para extrair texto do screenshot usando OCR
def extrair_texto(imagem_path):
    # Abre a imagem
    img = Image.open(imagem_path)
    # Extrai o texto
    texto = pytesseract.image_to_string(img)
    return texto.strip()

# Função para enviar texto para Ollama e obter análise
def analisar_com_ollama(texto):
    # URL do Ollama local
    url = 'http://localhost:11435/api/generate'
    # Prompt para análise
    prompt = f"Analise o seguinte texto extraído de uma captura de tela: {texto}"
    # Dados para a requisição
    data = {
        'model': 'mistral',
        'prompt': prompt,
        'stream': False
    }
    # Faz a requisição POST
    response = requests.post(url, json=data)
    if response.status_code == 200:
        resultado = response.json()
        return resultado.get('response', 'Erro na resposta')
    else:
        return f'Erro: {response.status_code}'

# Função principal
def main():
    # Captura o screenshot
    imagem_path = capturar_screenshot()
    # Extrai o texto
    texto_extraido = extrair_texto(imagem_path)
    # Envia para Ollama e obtém análise
    analise = analisar_com_ollama(texto_extraido)
    # Imprime a análise
    print(analise)

# Executa o script
if __name__ == '__main__':
    main()