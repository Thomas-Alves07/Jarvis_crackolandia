import speech_recognition as sr
import pyautogui
import time
import subprocess
import os
from PIL import Image
import pytesseract
import pyttsx3


def falar(texto):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'portuguese' in voice.name.lower() or 'brazil' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    engine.say(texto)
    engine.runAndWait()
# Configuração do motor de voz
    engine.setProperty("rate", 180)
    engine.setProperty("volume", 1.0)

def textos_centralizados(texto):
    print(texto.center(80))

# Função para testar o microfone
def testar_microfone():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n\n\n")
        textos_centralizados("-- Jarvis --   ")
        textos_centralizados("Sistema iniciando...\n\n") 
        falar("Jarvis está iniciando.")
        time.sleep(0.5) 
        textos_centralizados("Testando microfone... Fale algo.")
        falar("Testando microfone, Fale algo.")
        audio = recognizer.listen(source)
    try:
        texto = recognizer.recognize_google(audio, language='pt-BR')
        textos_centralizados(f"Você disse: {texto} \n")
        falar(f"Eu ouvi {texto}")
        time.sleep(0.5)
        return True
    except sr.UnknownValueError:
        print("Não entendi o áudio. \n")
        falar("Não entendi o áudio.")
        return False
    except sr.RequestError:
        textos_centralizados("Erro na solicitação ao serviço de reconhecimento. \n")
        falar("Erro na solicitação ao serviço de reconhecimento.")
        return False

# Função para ouvir comandos
def ouvir_comando():
    recognizer = sr.Recognizer()  # ← Adicione isto
    with sr.Microphone() as source:
        print("Ouvindo seu comando... \n")
        falar("Diga o comando.")
        time.sleep(0.5)
        audio = recognizer.listen(source)  # ← Mude aqui
    try:
        comando = recognizer.recognize_google(audio, language='pt-BR').lower()  # ← Mude aqui
        textos_centralizados(f"Comando reconhecido: {comando} \n")
        falar(f"Executando comando")
        return comando
    except sr.UnknownValueError:
        print("Não entendi o comando.\n")
        falar("Não conseguir entender o comando.")
        return ""
    except sr.RequestError:
        print("Erro na solicitação.\n")
        falar("Erro na solicitação.")
        return ""

# Função para escrever texto
def escrever_texto(texto):
    pyautogui.write(texto, interval=0.05)
    textos_centralizados(f"Texto escrito: {texto} \n")
    falar(f"Texto escrito: {texto}")

# Função para clicar em uma posição
def clicar(posicao):
    if posicao == "centro":
        pyautogui.click(pyautogui.size()[0] // 2, pyautogui.size()[1] // 2)
    else:
        # Assumindo coordenadas, mas pode ser expandido
        pass
    textos_centralizados("Clique executado.\n")
    falar("Clique executado Senhor.")

# Função para tirar screenshot
def tirar_screenshot():
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot.png")
    textos_centralizados("Captura de tela salvo como screenshot.png \n")
    falar("Captura de tela salvo como screenshot.png")
    time.sleep(0.5)

# Função para analisar tela (usando OCR)
def analisar_tela():
    screenshot = pyautogui.screenshot()
    texto = pytesseract.image_to_string(screenshot, lang='por')
    textos_centralizados(f"Texto na tela: {texto} \n")
    falar("Análise da tela concluída.")
    return texto

# Função para abrir Chrome e pesquisar no Google
def abrir_chrome_google(PESQUISA):
    pyautogui.hotkey('win', 'r')
    time.sleep(1) # Aguarda o menu abrir
     # 2. Digita 'chrome' e pressiona Enter
    pyautogui.write('chrome')
    pyautogui.press('enter')
    # 3. Aguarda o navegador abrir
    time.sleep(1)        
    # Clica na posição X=699 e Y=669
    pyautogui.click(699, 669)
    pyautogui.hotkey('control', 't')  # Abre nova aba    
    textos_centralizados("Google Chrome aberto Sr.\n")
    falar("Google aberto com sucesso, senhor.")
    time.sleep(0.5)

## Designado para Criar mais funções
def abrir_valorant():
    pyautogui.hotkey('win', 'r')
    time.sleep(1)
    pyautogui.write(r'C:\Users\Pc Gamer\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Riot Games\VALORANT.lnk')
    pyautogui.press('enter')
    textos_centralizados("Carregando Valorante Sr.\n")
    falar("Carregando Valorante, senhor.")
    time.sleep(0.5)

def abrir_spotify():
    pyautogui.hotkey('win', 'r')
    time.sleep(1)
    pyautogui.write('Spotify')
    pyautogui.press('enter')
    time.sleep(2)  # Aguarda o Spotify abrir
    pyautogui.hotkey('ctrl', 'l')  # Foca na barra de endereços
    time.sleep(1)  # Aguarda o foco
    pyautogui.write('minhas curtidas')  # URL para suas músicas curtidas
    pyautogui.press('enter')
    time.sleep(4)  # Aguarda a página carregar
    pyautogui.press('tab')  # Navega para a lista de músicas
    pyautogui.press('enter')  # Seleciona a lista de músicas
    time.sleep(2)  # Aguarda a lista carregar
    pyautogui.press('tab')  # Navega para o botão de play
    time.sleep(0.5)  # Aguarda o foco
    pyautogui.press('tab')
    time.sleep(0.5)  # Aguarda o foco
    pyautogui.press('enter')  # Pressiona play
    textos_centralizados("Abrindo Spotify Sr.\n")
    falar("Tocando suas curtidas no Spotify, senhor.")
    time.sleep(0.5)

def abrir_youtube(pesquisa):
    pyautogui.hotkey('win', 'r')
    time.sleep(1)
    pyautogui.write('chrome')
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.click(699, 669)
    time.sleep(1.5)  # Aguarda o navegador abrir
    pyautogui.hotkey('ctrl', 't')  # Abre nova aba
    time.sleep(3)  # Aguarda a nova aba abrir
    pyautogui.write(f'www.youtube.com')
    pyautogui.press('enter')
    textos_centralizados("YouTube aberto Sr.\n")
    falar("YouTube aberto com sucesso, senhor.")
    time.sleep(0.5)

def minimizar_janela():
    pyautogui.hotkey('win', 'm')
    textos_centralizados("Minimizando todas as janelas Sr.\n")
    falar("Minimizei todas as janelas senhor.")
    time.sleep(0.5)



# Função principal
def main():
    if not testar_microfone():
        textos_centralizados("Falha no teste do microfone. Encerrando. \n".center(80))
        falar("Falha no teste do microfone. Encerrando.")
        return
    
    textos_centralizados("Jarvis pronto Sr! Diga 'sair' para encerrar. \n")
    falar("Jarvis pronto para o serviço, diga sair para encerrar o sistema.") 

    while True:
        comando = ouvir_comando()
        if "sair" in comando:
            textos_centralizados("--Encerrando sistema Jarvis-- \n")
            falar("Por hoje é só, até mais senhor.")
            break
        elif "escrever" in comando:
            # Exemplo: "escrever olá mundo"
            texto = comando.replace("escrever", "").strip()
            escrever_texto(texto)
        elif "clicar" in comando:
            clicar("centro")  # Simplificado
        elif "screenshot" in comando:
            tirar_screenshot()
        elif "analisar tela" in comando:
            analisar_tela()
        elif "abrir chrome" in comando or "google" in comando:
            # Exemplo: "abrir nova aba pesquisar python"
            pesquisa = comando.replace("abrir chrome", "").replace("google", "").strip()
            abrir_chrome_google(pesquisa)
        elif "abrir youtube" in comando or "youtube" in comando:
            pesquisa = comando.replace("abrir youtube", "").replace("youtube", "").strip()
            abrir_youtube(pesquisa)
        elif "abrir valorante" in comando or "valorant" in comando:
            abrir_valorant()
        elif "abrir spotify" in comando or "spotify" in comando:
            abrir_spotify()
        elif "minimizar janelas" in comando or "minimizar" in comando:
            minimizar_janela()
        else:
            print("Comando não reconhecido. \n")
            falar("Comando não reconhecido.")
        time.sleep(0.5)  # Pequena pausa

if __name__ == "__main__":
    main()
