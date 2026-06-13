import speech_recognition as sr

# Função para capturar áudio e converter para texto em português
def reconhecer_fala():
    # Inicializar o reconhecedor de fala
    r = sr.Recognizer()
    
    # Usar o microfone como fonte de áudio
    with sr.Microphone() as source:
        print("Ajustando para ruído ambiente... Aguarde.")
        r.adjust_for_ambient_noise(source)  # Ajustar para ruído ambiente
        print("Pronto! Fale algo em português.")
        
        # Capturar o áudio do microfone
        audio = r.listen(source)
        
        try:
            # Reconhecer o áudio usando Google Speech Recognition em português brasileiro
            texto = r.recognize_google(audio, language='pt-BR')
            print(f"Texto reconhecido: {texto}")
            return texto  # Retornar o texto reconhecido
        except sr.UnknownValueError:
            print("Erro: Não foi possível entender o áudio. Tente falar mais claramente.")
            return None
        except sr.RequestError as e:
            print(f"Erro na requisição ao serviço de reconhecimento: {e}")
            return None

# Exemplo de uso: chamar a função
if __name__ == "__main__":
    texto_reconhecido = reconhecer_fala()
    if texto_reconhecido:
        print(f"Texto final: {texto_reconhecido}")
    else:
        print("Nenhum texto foi reconhecido.")