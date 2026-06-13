import pyautogui
import pyperclip
import time
from PIL import Image
import pytesseract

# Function to perform a click at specified coordinates
def click(x, y):
    pyautogui.click(x, y)
    time.sleep(0.5)  # Small delay for stability

# Function to take a screenshot of the screen or a region
def screenshot(region=None):
    if region:
        img = pyautogui.screenshot(region=region)
    else:
        img = pyautogui.screenshot()
    return img

# Function to analyze screen using OCR
def analyze_screen(image):
    text = pytesseract.image_to_string(image)
    return text

# Improved typing function: Use clipboard to paste text instead of typing character by character
# This fixes issues with accented characters by pasting the entire string at once
def type_text(text, x=None, y=None):
    # Copy text to clipboard
    pyperclip.copy(text)
    # If coordinates provided, click there first
    if x is not None and y is not None:
        click(x, y)
    # Paste the text
    pyautogui.hotkey('ctrl', 'v')  # For Windows/Linux; use 'command' for Mac if needed
    time.sleep(0.5)

# Example usage (can be integrated into Jarvis V8 logic)
# click(100, 200)
# img = screenshot()
# text = analyze_screen(img)
# type_text('Olá, mundo! Café', 300, 400)  # Pasting accented text