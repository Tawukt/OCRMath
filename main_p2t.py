from pix2text import Pix2Text
from PIL import ImageGrab
from PIL import BmpImagePlugin
from PIL import PngImagePlugin
import pyperclip
import pyttsx3

#engine = pyttsx3.init()

#voice_id = "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0"
#engine.setProperty('voice', voice_id)

#engine.say("scan")
#engine.runAndWait()

img = ImageGrab.grabclipboard()

if type(img) != BmpImagePlugin.DibImageFile and type(img) != PngImagePlugin.PngImageFile:
    #engine.say("error")
    #engine.runAndWait()
    print("error") #to work with scripting
    exit()

p2t = Pix2Text.from_config()
out = p2t.recognize_formula(
    img
)

pyperclip.copy("$$"+out+"$$")
print("success") #to work with scripting
#engine.say("copied")
#engine.runAndWait()
