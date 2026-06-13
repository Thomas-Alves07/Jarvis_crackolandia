import pyautogui
import requests
from colorthief import ColorThief
import io

# Função para capturar screenshot
def capturar_screenshot():
    try:
        # Captura a tela inteira
        screenshot = pyautogui.screenshot()
        return screenshot
    except Exception as e:
        print(f"Erro ao capturar screenshot: {e}")
        return None

# Função para converter imagem em descrição de texto simples
def descrever_imagem(imagem):
    try:
        # Salva imagem em buffer para análise
        buffer = io.BytesIO()
        imagem.save(buffer, format='PNG')
        buffer.seek(0)
        
        # Obtém dimensões
        largura, altura = imagem.size
        
        # Obtém cores dominantes (até 5)
        color_thief = ColorThief(buffer)
        cores_dominantes = color_thief.get_palette(color_count=5)
        
        # Converte cores para nomes simples (aproximados)
        nomes_cores = []
        for cor in cores_dominantes:
            r, g, b = cor
            if r > 200 and g < 100 and b < 100:
                nomes_cores.append('vermelho')
            elif g > 200 and r < 100 and b < 100:
                nomes_cores.append('verde')
            elif b > 200 and r < 100 and g < 100:
                nomes_cores.append('azul')
            elif r > 200 and g > 200 and b < 100:
                nomes_cores.append('amarelo')
            elif r > 200 and g > 200 and b > 200:
                nomes_cores.append('branco')
            elif r < 50 and g < 50 and b < 50:
                nomes_cores.append('preto')
            else:
                nomes_cores.append('cinza')
        
        # Cria descrição
        descricao = f"Dimensões: {largura}x{altura}. Cores dominantes: {', '.join(nomes_cores)}."
        return descricao
    except Exception as e:
        print(f"Erro ao descrever imagem: {e}")
        return None

# Função para enviar descrição para Ollama e obter análise
def analisar_com_ollama(descricao):
    try:
        url = 'http://localhost:11435/api/generate'
        payload = {
            'model': 'mistral',
            'prompt': f"Analise a seguinte descrição de screenshot: {descricao}",
            'stream': False
        }
        resposta = requests.post(url, json=payload)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados.get('response', 'Análise não disponível.')
    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com Ollama: {e}")
        return None

# Função principal
def main():
    print("Iniciando captura de screenshot...")
    imagem = capturar_screenshot()
    if imagem is None:
        return
    
    print("Convertendo para descrição de texto...")
    descricao = descrever_imagem(imagem)
    if descricao is None:
        return
    
    print(f"Descrição gerada: {descricao}")
    
    print("Enviando para análise no Ollama...")
    analise = analisar_com_ollama(descricao)
    if analise is None:
        return
    
    print("Análise recebida:")
    print(analise)
    print("Processo concluído com sucesso!")

# Executa o script
if __name__ == "__main__":
    main()