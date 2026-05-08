import requests ,os , random
from gradio_client import Client
import google.generativeai as genai
from PIL import Image
genai.configure(api_key='YOUR_GOOGLE_API_KEY')
model = genai.GenerativeModel('gemini-pro')
model_v = genai.GenerativeModel('gemini-pro-vision')
def getprompt(word):
    answer = model.generate_content(f"I have a very important task for you , you have to carefully craft a prompt that will / can be used for image generation , the machine takes in tags of words and adds those features into the image as you give the prompt , THE PROMPT YOU WRITE MUST FOLLOW THIS FORMAT :[ 'tag1 , tag2 , tag3 ...]  , the tags can be anything that defines something or a noun of a verb or a small sentence , such as , desert , snowfall , rain , forest , car , red skirt , .... etc , please keep the prompt as long as 10-20 tags , please make sure to write the tags to define the main body of the image and then the surrounding,also please craft the prompt using the basic initial theme of : {word}")
    result = answer.text.strip("]").strip("[") + ",Masterpiece, extremely detailed, best quality, 4k , exceptionally good, cinematic still, bokeh, professional, 4k, highly detailed , (perfect body fit , slim , semi realistic)"
    print(result)
    return result
	
client = Client("Linaqruf/animagine-xl")
print("generating image")
result = client.predict(
                              getprompt("1human , on moon , white soil , wearing fit outfit , white outfit , space station, rover"),
		"lowres, (bad), text, error, fewer, extra, missing, worst quality, jpeg artifacts, low quality, watermark, unfinished, displeasing, oldest, early, chromatic aberration, signature, extra digits, artistic error, username, scan, [abstract], bad quality, deformed, mutated, ugly, disfigured, bad anatomy, bad hands, missing fingers, distorted , bad proportion , lowres , worst quality, ugly , artifacts, blurry , poor quality, blurry face , blurry eyes , blurry background",	# str  in 'Negative Prompt' Textbox component
		random.randint(0,2147483647),	# float (numeric value between 0 and 2147483647) in 'Seed' Slider component
		1248,	# float (numeric value between 512 and 2048) in 'Width' Slider component
		1248,	# float (numeric value between 512 and 2048) in 'Height' Slider component
		7,	# float (numeric value between 1 and 12) in 'Guidance scale' Slider component
		30,	# float (numeric value between 1 and 50) in 'Number of inference steps' Slider component
		"DPM++ 2M Karras",	# Literal['DPM++ 2M Karras', 'DPM++ SDE Karras', 'DPM++ 2M SDE Karras', 'Euler', 'Euler a', 'DDIM']  in 'Sampler' Dropdown component
		"Custom",	# Literal['1024 x 1024', '1152 x 896', '896 x 1152', '1216 x 832', '832 x 1216', '1344 x 768', '768 x 1344', '1536 x 640', '640 x 1536', 'Custom']  in 'Aspect Ratio' Radio component
		"(None)",	# Literal['(None)', 'Cinematic', 'Photographic', 'Anime', 'Manga', 'Digital Art', 'Pixel art', 'Fantasy art', 'Neonpunk', '3D Model']  in 'Style Preset' Radio component
		"(None)",	# Literal['(None)', 'Standard', 'Light', 'Heavy']  in 'Quality Tags Presets' Dropdown component
		False,	# bool  in 'Use Upscaler' Checkbox component
		0,	# float (numeric value between 0 and 1) in 'Strength' Slider component
		1,	# float (numeric value between 1 and 1.5) in 'Upscale by' Slider component
		False,	#'Add Quality Tags' 
		api_name="/run"
)
image  = result[0][0]['image']
print(image)
print("Image Fetched")
ima = Image.open(image)
print("Asking gemini ...")
try:
    response = model_v.generate_content([ima, "Caption the image very creatively, as to engage audience on the post where this image is going to be posted , keep the caption 10-20 words long and add emojis, special characters if necessary to define the post, write only 1 caption"])
    print(response.text)
    
    rp = response.text
except:
    rp = "#nft #pixelart #ai #aiart #aigenerated #sora #openai #art #wallpaper #beautiful #fun #chatgpt #python #painting #scenery #earth #queen #anime #manga #imagination"
from instagrapi import Client
cl = Client()
cl.login("YOUR_INSTAGRAM_USERNAME", "YOUR_INSTAGRAM_PASSWORD") # these cred ive kept jsut to test it
media = cl.photo_upload(image,f"{rp}\n\n#pixelart #ai #aiart #aigenerated #sora #openai #art #wallpaper #beautiful #fun")
#print(media)
print("UPLOADED !")



