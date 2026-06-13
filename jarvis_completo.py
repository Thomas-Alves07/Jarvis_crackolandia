import speech_recognition as sr
import pyautogui
import pyttsx3
import assistente_visaov2  # Módulo personalizado para análise visual

# Inicializar o reconhecedor de voz
def inicializar_reconhecedor():
    return sr.Recognizer()

# Inicializar o sintetizador de voz
def inicializar_voz():
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Velocidade da fala
    engine.setProperty('volume', 0.9)  # Volume
    return engine

# Função para capturar voz e reconhecer comando
def capturar_comando(reconhecedor):
    with sr.Microphone() as source:
        print("Ouvindo...")
        reconhecedor.adjust_for_ambient_noise(source)
        try:
            audio = reconhecedor.listen(source, timeout=5)
            comando = reconhecedor.recognize_google(audio, language='pt-BR')
            print(f"Comando reconhecido: {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            print("Não entendi o comando.")
            return None
        except sr.RequestError as e:
            print(f"Erro na requisição: {e}")
            return None
        except Exception as e:
            print(f"Erro geral: {e}")
            return None

# Função para analisar comando e executar ação
def executar_acao(comando):
    if 'clique' in comando:
        # Exemplo: clicar na posição (x, y)
        pyautogui.click(100, 100)  # Ajuste as coordenadas conforme necessário
        return "Clique executado."
    elif 'analisar' in comando:
        # Usar assistente_visaov2 para análise visual
        resultado = assistente_visaov2.analisar_imagem()  # Assumindo uma função no módulo
        return f"Análise visual: {resultado}"
    else:
        return "Comando não reconhecido."

# Função para responder em voz
def falar(engine, texto):
    engine.say(texto)
    engine.runAndWait()

# Loop principal
def main():
    reconhecedor = inicializar_reconhecedor()
    engine = inicializar_voz()
    falar(engine, "Assistente iniciado. Diga um comando.")
    
    while True:
        try:
            comando = capturar_comando(reconhecedor)
            if comando:
                resposta = executar_acao(comando)
                falar(engine, resposta)
        except KeyboardInterrupt:
            falar(engine, "Assistente encerrado.")
            break
        except Exception as e:
            print(f"Erro no loop: {e}")
            falar(engine, "Ocorreu um erro.")

if __name__ == "__main__":
    main()