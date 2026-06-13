import speech_recognition as sr
import pyttsx3
import pyautogui
import time
import requests
import json
import os
from PIL import ImageGrab

# Configurações
CONFIDENCE_THRESHOLD = 0.7  # Threshold de confiança para reconhecimento de voz
OLLAMA_URL = 'http://localhost:11435/api/generate'  # URL do Ollama (ajuste se necessário)
MODEL = 'mistral'  # Modelo do Ollama

# Inicializar reconhecedor de voz
recognizer = sr.Recognizer()

# Inicializar TTS
engine = pyttsx3.init()
engine.setProperty('rate', 180)  # Velocidade da fala
engine.setProperty('volume', 1.0)  # Volume
voices = engine.getProperty('voices')
for voice in voices:
    if 'pt' in voice.name.lower() or 'brazil' in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break

# Função para falar
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Função para ouvir
def listen():
    with sr.Microphone() as source:
        print("Ouvindo...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language='pt-BR')
            confidence = recognizer.recognize_google(audio, language='pt-BR', show_all=True)
            if confidence and 'alternative' in confidence:
                conf = confidence['alternative'][0]['confidence']
                if conf >= CONFIDENCE_THRESHOLD:
                    return text.lower()
                else:
                    return None
            return text.lower()
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            speak("Erro na conexão com o serviço de reconhecimento.")
            return None

# Função para processar comando com Ollama
def process_command(command):
    payload = {
        'model': MODEL,
        'prompt': f'Processar comando: {command}. Responda com ações específicas como clique, digitação ou screenshot, ou resposta textual.',
        'stream': False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            return result['response'].strip()
        else:
            return "Erro ao processar comando."
    except Exception as e:
        return f"Erro: {str(e)}"

# Função para executar ações
def execute_action(action):
    action = action.lower()
    if 'clique' in action or 'click' in action:
        pyautogui.click()
        speak("Clique executado.")
    elif 'digite' in action or 'type' in action:
        text_to_type = action.split('digite')[1].strip() if 'digite' in action else action.split('type')[1].strip()
        pyautogui.typewrite(text_to_type)
        speak("Texto digitado.")
    elif 'screenshot' in action:
        screenshot = ImageGrab.grab()
        screenshot.save('screenshot.png')
        speak("Screenshot salvo.")
    else:
        speak(action)  # Resposta textual

# Loop principal
def main():
    speak("Jarvis V5 ativado. Manda a boa.")
    while True:
        command = listen()
        if command:
            speak(f"Ta querendo dizer: {command}")
            response = process_command(command)
            execute_action(response)
        else:
            speak("Não entendi. Tente novamente.")
            time.sleep(1)  # Pequena pausa antes de tentar novamente

if __name__ == "__main__":
    main()
