from diffusers import StableDiffusionPipeline
import torch , random
from PIL import Image
from compel import Compel
import xformers
from instagrapi import Client
from datetime import datetime


if torch.cuda.is_available() == False:
    exit()

cl = Client()
cl.login("YOUR_INSTAGRAM_USERNAME", "YOUR_INSTAGRAM_PASSWORD")

pipeline = StableDiffusionPipeline.from_pretrained("digiplay/MengX_Mix_Real_v3", torch_dtype=torch.float16).to("cuda")
pipeline.load_lora_weights(r"D:\stable diffusion webuis\automatic1111\stable-diffusion-webui\models\Lora\more_details.safetensors")
pipeline.safety_checker = None
pipeline.requires_safety_checker = False
pipeline.enable_xformers_memory_efficient_attention()

def genlocal(pro , neg , width , height, n, steps,lora_weight):
    compel = Compel(tokenizer=pipeline.tokenizer, text_encoder=pipeline.text_encoder)
    generator = torch.Generator("cuda").manual_seed(random.randint(0, 9007199254740991))
    conditioning = compel.build_conditioning_tensor(pro)
    conditioningneg = compel.build_conditioning_tensor(neg)
    print("Generating Image")
    image = pipeline(
        #prompt = pro,
        prompt_embeds=conditioning,
        cross_attention_kwargs = {"scale": lora_weight},
        width=width,
        height=height,
        num_inference_steps= steps,
        guidance_scale=7,
        #negative_prompt=neg,
        negative_prompt_embeds=conditioningneg ,
        generator=generator).images[0]
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    name = f"{timestamp}image.jpg"
    image.save(name)
    return name

for i in range(4):
    prompt = "PROMPT"
    negative = "negative prompt here"
    steps = 25
    width = 792
    height = 1080
    lora_weight = 0.2
    caption = f"{datetime.now().strftime('%Y%m%d%H%M%S')}\n" \
          "Feeling fabulous and unstoppable 🌟\n" \
          "Chasing dreams and sunshine ☀️💖\n\n\n\n\n\n" \
          "#AI #art "
    cl.photo_upload(genlocal(prompt,negative, width , height , 1 ,steps ,lora_weight), caption)


