import speech_recognition as sr
import pyautogui
import pyttsx3
import time
import webbrowser
import os
from PIL import ImageGrab

# Inicializar o reconhecedor de fala
recognizer = sr.Recognizer()

# Inicializar o sintetizador de voz
engine = pyttsx3.init()
engine.setProperty('voice', 'pt-br')  # Tentar definir voz em português brasileiro, se disponível

# Função para falar
def falar(texto):
    engine.say(texto)
    engine.runAndWait()

# Função para ouvir comando
def ouvir_comando():
    with sr.Microphone() as source:
        print("Ouvindo...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=5)
            comando = recognizer.recognize_google(audio, language='pt-BR').lower()
            print(f"Comando reconhecido: {comando}")
            return comando
        except sr.UnknownValueError:
            falar("Desculpe, não entendi o comando.")
            return None
        except sr.RequestError:
            falar("Erro na conexão com o serviço de reconhecimento.")
            return None
        except Exception as e:
            falar(f"Erro ao ouvir: {str(e)}")
            return None

# Função para confirmar ação
def confirmar_acao(acao):
    falar(f"Você disse: {acao}. Confirmar execução? Diga sim ou não.")
    resposta = ouvir_comando()
    if resposta and 'sim' in resposta:
        return True
    else:
        falar("Ação cancelada.")
        return False

# Função para executar comando
def executar_comando(comando):
    try:
        if comando.startswith('escreva '):
            texto = comando.replace('escreva ', '')
            if confirmar_acao(f"Escrever: {texto}"):
                pyautogui.write(texto)
                falar("Texto escrito.")
        elif comando.startswith('clique em '):
            partes = comando.replace('clique em ', '').split(',')
            if len(partes) == 2:
                x, y = int(partes[0].strip()), int(partes[1].strip())
                if confirmar_acao(f"Clicar em {x}, {y}"):
                    pyautogui.click(x, y)
                    falar("Clique executado.")
            else:
                falar("Coordenadas inválidas.")
        elif comando == 'abra google':
            if confirmar_acao("Abrir Google"):
                webbrowser.open('https://www.google.com')
                falar("Google aberto.")
        elif comando == 'analise a tela':
            if confirmar_acao("Analisar a tela"):
                screenshot = ImageGrab.grab()
                screenshot.save('screenshot.png')
                falar("Screenshot salvo como screenshot.png.")
        elif comando.startswith('pressione '):
            tecla = comando.replace('pressione ', '')
            if confirmar_acao(f"Pressionar {tecla}"):
                pyautogui.press(tecla)
                falar("Tecla pressionada.")
        else:
            falar("Comando não reconhecido.")
    except Exception as e:
        falar(f"Erro ao executar comando: {str(e)}")

# Loop principal
while True:
    comando = ouvir_comando()
    if comando:
        executar_comando(comando)
    time.sleep(1)  # Pequena pausa para evitar sobrecarga