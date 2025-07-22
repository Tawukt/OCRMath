from texify.inference import batch_inference
from texify.model.model import load_model
from texify.model.processor import load_processor
from PIL import ImageGrab
import pyperclip

model = load_model()
processor = load_processor()
img = ImageGrab.grabclipboard() # Your image name here
results = batch_inference([img], model, processor)

for i in results:
    pyperclip.copy(i)

