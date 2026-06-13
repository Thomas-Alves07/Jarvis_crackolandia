import speech_recognition as sr
import pyttsx3
import pyautogui
import time
import subprocess
import os

# Inicializar o reconhecedor de fala
recognizer = sr.Recognizer()

# Inicializar o sintetizador de voz
engine = pyttsx3.init()
engine.setProperty('voice', 'pt-br')  # Definir voz em português brasileiro, se disponível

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
            comando = recognizer.recognize_google(audio, language='pt-BR')
            print(f"Comando reconhecido: {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            falar("Não entendi o comando. Tente novamente.")
            return None
        except sr.RequestError:
            falar("Erro na conexão com o serviço de reconhecimento.")
            return None
        except Exception as e:
            falar("Erro ao ouvir comando.")
            print(f"Erro: {e}")
            return None

# Função para executar comando

def executar_comando(comando):
    try:
        if comando.startswith("escreva "):
            texto = comando.replace("escreva ", "")
            pyautogui.write(texto)
            falar("Texto escrito.")
        elif comando.startswith("clique em "):
            partes = comando.replace("clique em ", "").split(",")
            if len(partes) == 2:
                x = int(partes[0].strip())
                y = int(partes[1].strip())
                pyautogui.click(x, y)
                falar("Clique executado.")
            else:
                falar("Coordenadas inválidas.")
        elif comando == "abra google":
            subprocess.run(["start", "https://www.google.com"], shell=True)  # Para Windows
            falar("Google aberto.")
        elif comando == "analise a tela":
            screenshot = pyautogui.screenshot()
            screenshot.save("analise_tela.png")
            falar("Análise da tela salva como analise_tela.png.")
        elif comando.startswith("pressione "):
            tecla = comando.replace("pressione ", "").strip()
            pyautogui.press(tecla)
            falar(f"Tecla {tecla} pressionada.")
        else:
            falar("Comando não reconhecido.")
    except Exception as e:
        falar("Erro ao executar comando.")
        print(f"Erro: {e}")

# Loop principal

def main():
    falar("Jarvis V3 ativado. Estou ouvindo.")
    while True:
        comando = ouvir_comando()
        if comando:
            executar_comando(comando)
        time.sleep(1)  # Pequena pausa para evitar sobrecarga

if __name__ == "__main__":
    main()