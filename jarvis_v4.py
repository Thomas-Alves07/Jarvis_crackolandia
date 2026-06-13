# Jarvis V4 FINAL - Assistente de Voz em Python
# Este script captura voz em português, reconhece comandos e executa ações diretamente.
# Responde em voz usando TTS. Suporta comandos específicos.
# Usa webbrowser.open() para abrir URLs.
# Inclui tratamento de erros robusto e loop contínuo.

# Importações necessárias
import speech_recognition as sr
import pyttsx3
import pyautogui
import webbrowser
import time

# Inicializar o reconhecedor de fala
reconhecedor = sr.Recognizer()

# Inicializar o motor de TTS
motor_tts = pyttsx3.init()
motor_tts.setProperty('voice', 'pt-br')  # Definir voz para português brasileiro, se disponível

# Função para falar (responder em voz)
def falar(texto):
    motor_tts.say(texto)
    motor_tts.runAndWait()

# Função para ouvir e reconhecer fala em português
def ouvir():
    with sr.Microphone() as fonte:
        print("Ouvindo...")
        reconhecedor.adjust_for_ambient_noise(fonte)
        try:
            audio = reconhecedor.listen(fonte, timeout=5)
            comando = reconhecedor.recognize_google(audio, language='pt-BR')
            print(f"Comando reconhecido: {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            falar("Não entendi o comando. Tente novamente.")
            return ""
        except sr.RequestError:
            falar("Erro de conexão com o serviço de reconhecimento.")
            return ""
        except Exception as e:
            falar(f"Erro ao ouvir: {str(e)}")
            return ""

# Função para testar cada comando antes de usar (simulação)
def testar_funcoes():
    # Teste de fala
    falar("Testando fala.")
    time.sleep(1)
    
    # Teste de clique (clique no centro da tela, cuidado!)
    # pyautogui.click(500, 500)  # Descomentado apenas para teste real
    print("Teste de clique: OK (simulado)")
    
    # Teste de escrita
    # pyautogui.write("Teste de escrita")  # Descomentado apenas para teste real
    print("Teste de escrita: OK (simulado)")
    
    # Teste de abertura de URL
    # webbrowser.open('https://www.google.com')  # Descomentado apenas para teste real
    print("Teste de abertura de URL: OK (simulado)")
    
    # Teste de screenshot
    # pyautogui.screenshot('teste_screenshot.png')  # Descomentado apenas para teste real
    print("Teste de screenshot: OK (simulado)")
    
    # Teste de pressionar tecla
    # pyautogui.press('a')  # Descomentado apenas para teste real
    print("Teste de pressionar tecla: OK (simulado)")
    
    falar("Testes concluídos.")

# Loop principal contínuo
def main():
    falar("Jarvis V4 ativado. Diga um comando.")
    while True:
        comando = ouvir()
        if not comando:
            continue
        
        try:
            if "escreva" in comando:
                # Extrair texto após "escreva "
                partes = comando.split("escreva ", 1)
                if len(partes) > 1:
                    texto = partes[1]
                    pyautogui.write(texto)
                    falar(f"Escrevi: {texto}")
                else:
                    falar("Comando 'escreva' incompleto.")
            
            elif "clique em" in comando:
                # Extrair coordenadas após "clique em "
                partes = comando.split("clique em ", 1)
                if len(partes) > 1:
                    coords_str = partes[1].replace(" ", "").split(",")
                    if len(coords_str) == 2:
                        x, y = int(coords_str[0]), int(coords_str[1])
                        pyautogui.click(x, y)
                        falar(f"Cliquei em {x}, {y}")
                    else:
                        falar("Coordenadas inválidas para clique.")
                else:
                    falar("Comando 'clique em' incompleto.")
            
            elif "abra google" in comando:
                webbrowser.open('https://www.google.com')
                falar("Abrindo Google.")
            
            elif "analise a tela" in comando:
                # Simular análise: tirar screenshot
                pyautogui.screenshot('analise_tela.png')
                falar("Tela analisada. Screenshot salvo como 'analise_tela.png'.")
            
            elif "pressione" in comando:
                # Extrair tecla após "pressione "
                partes = comando.split("pressione ", 1)
                if len(partes) > 1:
                    tecla = partes[1].strip()
                    pyautogui.press(tecla)
                    falar(f"Pressionada a tecla: {tecla}")
                else:
                    falar("Comando 'pressione' incompleto.")
            
            else:
                falar("Comando não reconhecido. Tente 'escreva [texto]', 'clique em [x],[y]', 'abra google', 'analise a tela' ou 'pressione [tecla]'.")
        
        except ValueError:
            falar("Erro de valor. Verifique os parâmetros do comando.")
        except Exception as e:
            falar(f"Erro ao executar comando: {str(e)}")
        
        time.sleep(1)  # Pequena pausa para evitar loops rápidos

# Executar testes antes de iniciar o loop principal
if __name__ == "__main__":
    testar_funcoes()
    main()