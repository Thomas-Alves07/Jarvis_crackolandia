import speech_recognition as sr
import pyttsx3
import pyautogui
import time
import requests
import base64
from PIL import Image
import io
import subprocess
import os

# Inicializar reconhecedor de voz
def testar_microfone():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            print("Testando microfone por 3 segundos...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=3)
            return True
        except Exception as e:
            print(f"Erro no microfone: {e}")
            return False

# Função para obter comando
def obter_comando(usar_microfone):
    if usar_microfone:
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                print("Ouvindo...")
                audio = recognizer.listen(source)
                comando = recognizer.recognize_google(audio, language='pt-BR')
                print(f"Comando reconhecido: {comando}")
                return comando.lower()
            except sr.UnknownValueError:
                falar("Não entendi o comando. Tente novamente.")
                return None
            except sr.RequestError as e:
                falar(f"Erro no serviço de reconhecimento: {e}")
                return None
    else:
        comando = input("Digite o comando: ").lower()
        return comando

# Função para falar
def falar(texto):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'portuguese' in voice.name.lower() or 'brazil' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    engine.say(texto)
    engine.runAndWait()

# Função para executar comandos
def executar_comando(comando):
    if comando.startswith("escreva "):
        texto = comando.replace("escreva ", "")
        pyautogui.typewrite(texto)
        falar(f"Escrevi: {texto}")
    elif comando.startswith("clique em "):
        try:
            coords = comando.replace("clique em ", "").split(",")
            x, y = int(coords[0].strip()), int(coords[1].strip())
            pyautogui.click(x, y)
            falar(f"Cliquei em {x}, {y}")
        except ValueError:
            falar("Coordenadas inválidas.")
    elif comando == "analise a tela":
        screenshot = pyautogui.screenshot()
        img_buffer = io.BytesIO()
        screenshot.save(img_buffer, format='PNG')
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode('utf-8')
        try:
            response = requests.post('http://localhost:11435/api/generate', json={
                'model': 'llava',  # Assumindo modelo com visão
                'prompt': 'Descreva o que você vê nesta imagem.',
                'images': [img_base64],
                'stream': False
            })
            if response.status_code == 200:
                resultado = response.json()['response']
                falar(f"Análise: {resultado}")
            else:
                falar("Erro ao analisar a imagem.")
        except Exception as e:
            falar(f"Erro na análise: {e}")
    elif comando == "screenshot":
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        falar("Captura de tela salvo como screenshot.png")


    elif comando in ["abra o google", "abre o google", "abrir o google", "abre o chrome", "abra o chrome", "abrir o chrome", "abre o navegador"]:
        # 1. Abre o menu Executar (Windows + R)
        pyautogui.hotkey('win', 'r')
        time.sleep(0.5) # Aguarda o menu abrir
        # 2. Digita 'chrome' e pressiona Enter
        pyautogui.write('chrome')
        pyautogui.press('enter')
        # 3. Aguarda o navegador abrir
        time.sleep(2)        
        # Clica na posição X=699 e Y=669
        pyautogui.click(699, 669)
        falar("Google Chrome aberto Senhor.")



def menu_opcoes():
    """Exibe o menu de opções."""
    falar("Menu de opções: 1. Digitar texto, 2. Clicar mouse, 3. Tirar captura de tela, 4. Analisar tela, 5. Sair.")
    comando = reconhecer_voz()
    if comando:
        if 'digitar' in comando:
            falar("O que você quer digitar?")
            texto = reconhecer_voz()
            if texto:
                digitar_texto(texto)
        elif 'clicar' in comando:
            clicar_mouse()
        elif 'Captura' in comando:
            imagem = tirar_screenshot()
            falar("Deseja analisar a tela?")
            resposta = reconhecer_voz()
            if 'sim' in resposta:
                analisar_tela_com_ollama(imagem)
        elif 'analisar' in comando:
            imagem = tirar_screenshot()
            analisar_tela_com_ollama(imagem)
        elif 'sair' in comando:
            falar("Meu dia acaba aqui, obrigado.")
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
    if not detectar_microfone():
        falar("Microfone não detectado. Deseja reiniciar o programa?")
        resposta = input("Digite 'sim' para reiniciar: ").lower()
        if resposta == 'sim':
            reiniciar_programa()
        else:
            sys.exit()


    elif comando in ["sair", "exit"]:
        falar("Chega por hoje... tô fechando as portas")
        return False
    else:
        falar("Comando não reconhecido.")
    return True

def reiniciar_programa():
        """Reinicia o programa."""
        falar("Reiniciando o programa.")
        subprocess.call([sys.executable] + sys.argv)
        sys.exit()


# Loop principal
def main():
    usar_microfone = testar_microfone()
    if usar_microfone:
        falar("Microfone funcionando. Fala daí seu porra.")
    if not testar_microfone:
        falar("Microfone não detectado. Deseja reiniciar o programa?")
        resposta = input("Digite 'sim' para reiniciar: ").lower()
        if resposta == 'sim':
            reiniciar_programa()
        else:
            sys.exit()

    
while True:
        comando = obter_comando(usar_microfone)
        if comando:
            if not executar_comando(comando):
                break
        time.sleep(1)

if __name__ == "__main__":
    main()