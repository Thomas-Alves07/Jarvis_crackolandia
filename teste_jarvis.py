print("Teste 1: Iniciando...")

try:
    import speech_recognition as sr
    print("✓ speech_recognition importado")
except ImportError:
    print("✗ Erro: speech_recognition não está instalado")

try:
    import pyttsx3
    print("✓ pyttsx3 importado")
except ImportError:
    print("✗ Erro: pyttsx3 não está instalado")

try:
    import pyautogui
    print("✓ pyautogui importado")
except ImportError:
    print("✗ Erro: pyautogui não está instalado")

try:
    import requests
    print("✓ requests importado")
except ImportError:
    print("✗ Erro: requests não está instalado")

print("Teste concluído!")
input("Pressione Enter para sair...")