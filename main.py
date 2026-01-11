from PIL import ImageGrab
import sc
import base64

# return img b64
def GetImage():
    sc.DoScreenshot()
    i = "image.jpg"
    try:
        with open(i, "rb") as archive:
            
            bytesImg = archive.read()
            imgConvertedBase64 = base64.b64encode(bytesImg)
            return imgConvertedBase64
        
    except IOError as e:
        return "Error"+e 
