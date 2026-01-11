import io
from PIL import ImageGrab
import time
import requests

def DoScreenshot():

    screenshot = io.BytesIO()
    image = ImageGrab.grab().save(screenshot, "JPEG")

    with open(f"image.jpg", "wb") as img:
        img.write(screenshot.getvalue())
        screenshot.close()

