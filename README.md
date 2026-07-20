# Roblox Jarvis AI Bot

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

An autonomous AI chatbot assistant built specifically for Roblox, powered by the Google Gemini API. This bot reads the game chat in real-time using Optical Character Recognition (OCR), processes user questions with a Tony Stark J.A.R.V.I.S. personality, and automatically types the responses back into the game.

> **Note**: This project was co-developed by **Ludzof** and **Antigravity** (Google DeepMind's agentic AI coding assistant).

## Features

* **Real-time OCR Vision:** Uses Tesseract OCR with custom scaling, binarization, and color-inversion to accurately read the white-on-black Roblox chat overlay.
* **Auto-Typing:** Automatically simulates keystrokes to type and send responses in-game.
* **Smart Loop Protection:** Prevents the bot from accidentally reading its own messages or triggering on usernames.
* **Live Dashboard:** A custom terminal UI that actively tracks your API Requests Per Minute (RPM) and total Session Tokens used to prevent rate-limiting.
* **Tony Stark Persona:** The AI is strictly prompted to respond with the dry, witty, and highly competent tone of J.A.R.V.I.S.

---

## 🛠️ Setup Guide

### Step 1: Install Required Software
1. Install [Python](https://www.python.org/downloads/). When installing, make sure to check the box that says **"Add Python.exe to PATH"** at the bottom of the installer!
2. Install Tesseract OCR (the engine that reads the screen). Download the Windows installer here: [Tesseract Windows Installer](https://github.com/UB-Mannheim/tesseract/wiki)
   * **IMPORTANT:** You MUST install it exactly to the default folder: `C:\Program Files\Tesseract-OCR\`

### Step 2: Install Dependencies
Double-click the `install_requirements.bat` file. This will automatically download all the Python modules the bot needs to run.

### Step 3: Calibrate Your Screen
Because your monitor is a different size and resolution than others, the bot needs to know exactly where to look for your Roblox chat box!
1. Open Roblox and load into any game.
2. Double-click `calibration.py` (it will open a black window).
3. Follow the instructions: Hover your mouse over the **Top-Left** corner of the chat box and press Enter. Then hover over the **Bottom-Right** corner and press Enter.
4. It will spit out 4 numbers (e.g., `10, 10, 500, 350`).
5. Open `jarvis_bot.py` with Notepad. Find the lines at the very top that say `CHAT_X`, `CHAT_Y`, `CHAT_WIDTH`, `CHAT_HEIGHT` and replace those numbers with your new ones! Save the file.

### Step 4: Add Your API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey) and generate a free API key.
2. Open the `.env.example` file, paste your key inside, and rename the file to `.env`.

---

## 🚀 How to Run

Simply double-click `run_bot.bat` while in a Roblox game, and type `jarvis ` in the chat to test it! 

To instantly stop the bot at any time, just tap the **ESC** key.
