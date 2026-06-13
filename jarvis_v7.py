import speech_recognition as sr
import pyautogui
import time
import requests
from PIL import ImageGrab
import ollama

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Fala daí...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language='pt-BR')
            print(f"Você disse: {text}")
            return text.lower()
        except sr.UnknownValueError:
            print("Não entendi o áudio.")
            return None
        except sr.RequestError:
            print("Erro na solicitação.")
            return None

def execute_command(command):
    if 'digite' in command:
        text_to_type = command.replace('digite', '').strip()
        pyautogui.typewrite(text_to_type)
    elif 'clique' in command:
        pyautogui.click()
    elif 'screenshot' in command:
        screenshot = ImageGrab.grab()
        screenshot.save('screenshot.png')
        print("Screenshot salvo como screenshot.png")
    elif 'analisar tela' in command:
        screenshot = ImageGrab.grab()
        screenshot.save('temp_screenshot.png')
        # Assuming Ollama is running locally
        response = ollama.chat(model='llama2', messages=[{'role': 'user', 'content': 'Analise esta imagem: [descrição da tela]'}])
        print(response['message']['content'])
    else:
        print("Comando não reconhecido.")

def main():
    while True:
        command = recognize_speech()
        if command:
            execute_command(command)
        time.sleep(1)

if __name__ == "__main__":
    main()