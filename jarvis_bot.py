import os
import time
import re
import requests
import pyperclip
import difflib
from PIL import ImageGrab, ImageOps
import pytesseract
import pydirectinput
import keyboard
from dotenv import load_dotenv
import sys

# Enable ANSI colors in Windows CMD
os.system("color")

# --- CONFIGURATION ---
# IMPORTANT: You MUST update the Tesseract path if it's installed somewhere else.
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Set these values to what you found using calibration.py
CHAT_X = 10
CHAT_Y = 10
CHAT_WIDTH = 500
CHAT_HEIGHT = 350
CHAT_BBOX = (CHAT_X, CHAT_Y, CHAT_X + CHAT_WIDTH, CHAT_Y + CHAT_HEIGHT)

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY or GEMINI_API_KEY == "your_api_key_here":
    print("Error: GEMINI_API_KEY not found or is set to default in .env file.")
    exit(1)

processed_questions = []
last_api_time = 0
last_debug_text = ""
COOLDOWN_SECONDS = 5 # Google Gemini free tier limit is 15 RPM. 5 seconds ensures max 12 RPM.

api_calls_this_minute = 0
minute_start_time = time.time()
total_tokens_used = 0

def update_status_bar():
    global api_calls_this_minute, minute_start_time, total_tokens_used
    # Reset tracker if 60 seconds passed
    if time.time() - minute_start_time >= 60:
        api_calls_this_minute = 0
        minute_start_time = time.time()
        
    color = "\033[92m" # Green (Safe)
    if api_calls_this_minute >= 10:
        color = "\033[93m" # Yellow (Warning)
    if api_calls_this_minute >= 15:
        color = "\033[91m" # Red (Danger / Rate Limited)
        
    bar = f"{color}=== [API USAGE: {api_calls_this_minute}/15 RPM | TOKENS: {total_tokens_used}] ===\033[0m"
    # \r goes to start of line, \033[K clears the current line, then prints the bar without a newline
    sys.stdout.write(f"\r\033[K{bar}")
    sys.stdout.flush()

def log(msg):
    # Whenever we want to print something normally, we clear the status bar line,
    # print the message with a newline, and then reprint the status bar at the bottom.
    sys.stdout.write(f"\r\033[K{msg}\n")
    update_status_bar()

def get_ai_response(prompt):
    global api_calls_this_minute, minute_start_time, total_tokens_used
    
    if time.time() - minute_start_time >= 60:
        api_calls_this_minute = 0
        minute_start_time = time.time()
        
    api_calls_this_minute += 1
    log(f"Asking AI: {prompt}")
    
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": GEMINI_API_KEY
        }
        data = {
            "contents": [{
                "parts": [{
                    "text": f"You are Tony Stark's AI assistant operating inside a Roblox game. Adopt a dry, witty, highly competent, and slightly sarcastic British tone. NEVER use your own name in your responses to avoid infinite chat loops. Answer concisely (under 100 characters) and naturally. Question: {prompt}"
                }]
            }]
        }
        response = requests.post(url, headers=headers, json=data, timeout=10)
        response.raise_for_status()
        result = response.json()
        
        # Parse actual token usage from the API response
        tokens = result.get("usageMetadata", {}).get("totalTokenCount", 0)
        global total_tokens_used
        total_tokens_used += tokens
        update_status_bar()
        
        return result["candidates"][0]["content"]["parts"][0]["text"].strip()
    except requests.exceptions.Timeout:
        log("\n[GOOGLE API ERROR] Request timed out after 10 seconds.")
        return "I'm sorry, Google's servers are too slow to respond right now."
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            log(f"\n[GOOGLE API ERROR 429] You have hit a hard limit! Google says: {e.response.text}")
            return "I am receiving too many requests, sir. Please wait a moment."
        if e.response.status_code == 503:
            log(f"\n[GOOGLE API ERROR 503] Google servers are overloaded: {e.response.text}")
            return "My connection to Google's servers is temporarily overloaded. Please try again in a minute."
        log(f"\n[GOOGLE API ERROR] {e.response.text}")
        return "I'm sorry, I encountered a network error."
    except Exception as e:
        log(f"AI Error: {e}")
        return "I'm sorry, I encountered an error."

def read_chat():
    try:
        image = ImageGrab.grab(bbox=CHAT_BBOX)
        image = image.convert('L')
        width, height = image.size
        image = image.resize((width * 2, height * 2))
        image = ImageOps.invert(image)
        image = image.point(lambda p: 0 if p < 150 else 255)
        text = pytesseract.image_to_string(image, config='--psm 6')
        return text
    except Exception as e:
        log(f"OCR Error: {e}")
        return ""

def type_message(message):
    log(f"Typing message: {message}")
    message = message[:200]
    pyperclip.copy(message)
    pydirectinput.press('/')
    time.sleep(0.5) 
    pydirectinput.keyDown('ctrl')
    pydirectinput.press('v')
    pydirectinput.keyUp('ctrl')
    time.sleep(0.2)
    pydirectinput.press('enter')

def main():
    log("AI Assistant is starting...")
    log("Press 'ESC' ONCE to instantly stop the bot.")
    
    keyboard.add_hotkey('esc', lambda: os._exit(0))
    update_status_bar() # Print the initial bar
    
    while True:
        chat_text = read_chat()
        
        raw_lines = [line.strip() for line in chat_text.lower().split('\n') if line.strip() != '']
        
        messages = []
        for line in raw_lines:
            if ':' in line or ']' in line:
                messages.append(line)
            else:
                if messages:
                    messages[-1] += " " + line
                else:
                    messages.append(line)
        
        bottom_messages = messages[-3:]
        
        global last_debug_text
        current_debug_text = " | ".join(bottom_messages)
        if current_debug_text and current_debug_text != last_debug_text:
            log(f"\n[OCR VISION] {current_debug_text}")
            last_debug_text = current_debug_text
            
        for msg in bottom_messages:
            if "jarvis" in msg:
                match = re.search(r'jarvis\b[,\s]*(.*)', msg)
                if match:
                    question = match.group(1).strip()
                    if question.startswith(':') or question.startswith(']'):
                        continue
                    
                    normalized = re.sub(r'[^a-z0-9]', '', question)
                    
                    if len(normalized) > 2:
                        is_duplicate = False
                        for prev_q in processed_questions[-10:]:
                            if difflib.SequenceMatcher(None, normalized, prev_q).ratio() > 0.65:
                                is_duplicate = True
                                break
                        
                        if not is_duplicate:
                            log(f"\nDetected question: {question}")
                            processed_questions.append(normalized)
                            if len(processed_questions) > 50:
                                processed_questions.pop(0)
                            
                            global last_api_time
                            time_since_last = time.time() - last_api_time
                            if time_since_last < COOLDOWN_SECONDS:
                                sleep_time = COOLDOWN_SECONDS - time_since_last
                                log(f"Cooling down for {round(sleep_time, 1)}s to prevent 429 Error...")
                                time.sleep(sleep_time)
                            
                            answer = get_ai_response(question)
                            last_api_time = time.time()
                            
                            type_message(answer)
                            
                            time.sleep(1)
                        
        time.sleep(2.0)
        # Update the status bar every 2 seconds to refresh the timer even if no logs are printed
        update_status_bar()

if __name__ == "__main__":
    main()
