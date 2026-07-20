======================================
     ROBLOX JARVIS BOT - SETUP GUIDE
======================================

Hi! Your friend sent you this AI bot for Roblox. Before you run it, you need to do a quick 3-step setup because your computer and monitor are different!

STEP 1: INSTALL REQUIRED SOFTWARE
1. You need to install Python (https://www.python.org/downloads/). When installing, make sure to check the box that says "Add Python.exe to PATH" at the bottom!
2. You need to install Tesseract OCR (this is the engine that reads the screen). Download the Windows installer here: https://github.com/UB-Mannheim/tesseract/wiki
   *IMPORTANT: You MUST install it exactly to the default folder: C:\Program Files\Tesseract-OCR\

STEP 2: INSTALL DEPENDENCIES
1. Double-click the "install_requirements.bat" file. This will automatically download all the Python modules the bot needs to run.

STEP 3: CALIBRATE YOUR SCREEN
Because your monitor is a different size/resolution than your friend's, the bot needs to know exactly where to look for your Roblox chat box!
1. Open Roblox and get into a game.
2. Double-click "calibration.py" (it will open a black window).
3. Follow the instructions: Hover your mouse over the Top-Left corner of the chat and press Enter. Then hover over the Bottom-Right corner and press Enter.
4. It will spit out 4 numbers (like 10, 10, 500, 350).
5. Right-click "jarvis_bot.py" and open it with Notepad. Find the lines at the very top that say CHAT_X, CHAT_Y, CHAT_WIDTH, CHAT_HEIGHT and replace those numbers with your new ones! Save the file.

HOW TO RUN:
Simply double-click `run_bot.bat` while in a Roblox game, and type "jarvis " in the chat to test it! To instantly stop the bot at any time, just tap the ESC key.
