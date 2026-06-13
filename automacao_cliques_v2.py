# Script Python para executar ações de mouse e teclado usando pyautogui
# Baseado em comandos de texto fornecidos pelo usuário

import pyautogui
import time

# Função para confirmar a execução da ação
def confirmar_acao(acao):
    resposta = input(f"Confirmar execução da ação: {acao}? (s/n): ")
    return resposta.lower() == 's'

# Função para executar o comando
def executar_comando(comando):
    try:
        # Parsing do comando
        if comando.startswith("clique em"):
            # Exemplo: "clique em 100,200"
            partes = comando.split("clique em ")
            if len(partes) < 2:
                raise ValueError("Formato inválido para clique.")
            coords = partes[1].split(",")
            if len(coords) != 2:
                raise ValueError("Coordenadas inválidas para clique.")
            x, y = int(coords[0].strip()), int(coords[1].strip())
            acao = f"Clique em ({x}, {y})"
            if confirmar_acao(acao):
                pyautogui.click(x, y)
                print("Ação executada com sucesso.")
            else:
                print("Ação cancelada.")
        
        elif comando.startswith("digite "):
            # Exemplo: "digite Hello World"
            texto = comando.split("digite ")[1]
            acao = f"Digitar '{texto}'"
            if confirmar_acao(acao):
                pyautogui.typewrite(texto)
                print("Ação executada com sucesso.")
            else:
                print("Ação cancelada.")
        
        elif comando.startswith("pressione "):
            # Exemplo: "pressione enter"
            tecla = comando.split("pressione ")[1].strip()
            acao = f"Pressionar tecla '{tecla}'"
            if confirmar_acao(acao):
                pyautogui.press(tecla)
                print("Ação executada com sucesso.")
            else:
                print("Ação cancelada.")
        
        elif comando.startswith("espere "):
            # Exemplo: "espere 5"
            partes = comando.split("espere ")
            if len(partes) < 2:
                raise ValueError("Formato inválido para espera.")
            segundos = float(partes[1].strip())
            acao = f"Esperar {segundos} segundos"
            if confirmar_acao(acao):
                time.sleep(segundos)
                print("Ação executada com sucesso.")
            else:
                print("Ação cancelada.")
        
        elif comando.startswith("mova para "):
            # Exemplo: "mova para 100,200"
            partes = comando.split("mova para ")
            if len(partes) < 2:
                raise ValueError("Formato inválido para movimento.")
            coords = partes[1].split(",")
            if len(coords) != 2:
                raise ValueError("Coordenadas inválidas para movimento.")
            x, y = int(coords[0].strip()), int(coords[1].strip())
            acao = f"Mover para ({x}, {y})"
            if confirmar_acao(acao):
                pyautogui.moveTo(x, y)
                print("Ação executada com sucesso.")
            else:
                print("Ação cancelada.")
        
        else:
            raise ValueError("Comando não reconhecido.")
    
    except ValueError as e:
        print(f"Erro no parsing do comando: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")

# Exemplo de uso: o usuário fornece o comando
if __name__ == "__main__":
    comando = input("Digite o comando: ")
    executar_comando(comando)