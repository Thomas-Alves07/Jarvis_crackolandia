import speech_recognition as sr
import pyttsx3
import pyautogui
import time
import subprocess
import sys
import requests
from PIL import Image
import io
import base64

# Inicialização do motor de fala
engine = pyttsx3.init()
engine.setProperty('voice', 'pt-br')  # Voz em português brasileiro, se disponível

def falar(texto):
    """Fala o texto fornecido."""
    engine.say(texto)
    engine.runAndWait()


def reconhecer_voz():
    """Reconhece voz em português."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        falar("Ouvindo...")
        audio = recognizer.listen(source)
        try:
            texto = recognizer.recognize_google(audio, language='pt-BR')
            falar(f"Você disse: {texto}")
            return texto.lower()
        except sr.UnknownValueError:
            falar("Não entendi o que você disse.")
            return None
        except sr.RequestError:
            falar("Erro na solicitação de reconhecimento.")
            return None

def digitar_texto(texto):
    """Digita o texto fornecido."""
    pyautogui.typewrite(texto, interval=0.05)
    falar("Texto digitado.")

def clicar_mouse():
    """Clica no local atual do mouse."""
    pyautogui.click()
    falar("Clique realizado.")

def tirar_screenshot():
    """Tira um screenshot e salva como imagem."""
    screenshot = pyautogui.screenshot()
    screenshot.save('screenshot.png')
    falar("Screenshot tirado e salvo como screenshot.png.")
    return 'screenshot.png'

def analisar_tela_com_ollama(imagem_path):
    """Analisa a tela usando Ollama (assumindo API local)."""
    # Carrega a imagem
    with open(imagem_path, 'rb') as img_file:
        img_data = img_file.read()
    img_base64 = base64.b64encode(img_data).decode('utf-8')
    
    # Prompt para análise
    prompt = "Descreva o que você vê nesta imagem de tela."
    
    # Requisição para Ollama (ajuste o endpoint se necessário)
    response = requests.post('http://localhost:11434/api/generate', json={
        'model': 'llama2',  # Ou outro modelo
        'prompt': prompt,
        'images': [img_base64],
        'stream': False
    })
    
    if response.status_code == 200:
        resultado = response.json()['response']
        falar(f"Análise da tela: {resultado}")
        return resultado
    else:
        falar("Erro ao analisar a tela com Ollama.")
        return None

def menu_opcoes():
    """Exibe o menu de opções."""
    falar("Menu de opções: 1. Digitar texto, 2. Clicar mouse, 3. Tirar screenshot, 4. Analisar tela, 5. Sair.")
    comando = reconhecer_voz()
    if comando:
        if 'digitar' in comando:
            falar("O que você quer digitar?")
            texto = reconhecer_voz()
            if texto:
                digitar_texto(texto)
        elif 'clicar' in comando:
            clicar_mouse()
        elif 'screenshot' in comando:
            imagem = tirar_screenshot()
            falar("Deseja analisar a tela?")
            resposta = reconhecer_voz()
            if 'sim' in resposta:
                analisar_tela_com_ollama(imagem)
        elif 'analisar' in comando:
            imagem = tirar_screenshot()
            analisar_tela_com_ollama(imagem)
        elif 'sair' in comando:
            falar("Saindo do Jarvis.")
            sys.exit()
        else:
            falar("Comando não reconhecido.")

def reiniciar_programa():
    """Reinicia o programa."""
    falar("Reiniciando o programa.")
    subprocess.call([sys.executable] + sys.argv)
    sys.exit()

def main():
    """Função principal."""
    falar("Bem-vindo ao Jarvis V7 Melhorado!")

def detectar_microfone():
    """Detecta se há microfones disponíveis."""
    mic_list = sr.Microphone.list_microphone_names()
    if mic_list:
        falar("Microfones detectados. Selecionando o primeiro.")
        return True
    else:
        falar("Nenhum microfone detectado. Verifique suas configurações de áudio.")
        return False
    if not detectar_microfone():
        falar("Microfone não detectado. Deseja reiniciar o programa?")
        resposta = input("Digite 'sim' para reiniciar: ").lower()
        if resposta == 'sim':
            reiniciar_programa()
        else:
            sys.exit()
    
    while True:
        menu_opcoes()
        time.sleep(1)

if __name__ == "__main__":
    main()

