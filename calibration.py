from PIL import ImageGrab, ImageDraw

def calibrate_chat_region(x, y, width, height):
    print(f"Taking screenshot of region: X:{x}, Y:{y}, Width:{width}, Height:{height}")
    # Take a full screenshot
    screenshot = ImageGrab.grab()
    
    # Draw a red rectangle around the specified region
    draw = ImageDraw.Draw(screenshot)
    draw.rectangle([x, y, x + width, y + height], outline="red", width=5)
    
    print("Opening the screenshot. Please check if the RED BOX correctly surrounds the Roblox chat.")
    print("If it does not, adjust the CHAT_X, CHAT_Y, CHAT_WIDTH, and CHAT_HEIGHT values in calibration.py")
    screenshot.show()

if __name__ == "__main__":
    # Default assumptions for a 1920x1080 resolution
    # You will likely need to adjust these!
    CHAT_X = 10
    CHAT_Y = 10
    CHAT_WIDTH = 500
    CHAT_HEIGHT = 350
    
    calibrate_chat_region(CHAT_X, CHAT_Y, CHAT_WIDTH, CHAT_HEIGHT)
