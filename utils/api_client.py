import torch # This library is used for tensor computations and is essential for running the Stable Diffusion model locally. It allows us to leverage GPU acceleration if available, which significantly speeds up the image generation process.
from diffusers import StableDiffusionPipeline #This is the main class from the Hugging Face Diffusers library that provides a high-level interface for working with Stable Diffusion models. It simplifies the process of loading the model, generating images, and applying various configurations like guidance scale and inference steps.
import streamlit as st
from PIL import Image # The Python Imaging Library (PIL) is used for image processing tasks. In this code, it's primarily used to handle the generated images, allowing us to manipulate them and prepare them for display or download in the Streamlit app.
from io import BytesIO # This module provides a way to handle binary data in memory as if it were a file. In this code, it's used to convert the generated image into a format that can be easily sent over the network when using the API fallback option. It allows us to create an in-memory byte stream that can be read by the PIL Image class without needing to save the image to disk first.
import requests # The requests library is used for making HTTP requests to external APIs. In this code, it's specifically used in the `generate_via_api` function to send a POST request to the Stability AI API when the local generation fails and the API fallback option is enabled. It allows us to handle the communication with the API, including sending prompts and receiving generated images as responses.

# -----------------------------
# CONFIGURATION
# -----------------------------

MODEL_ID = "runwayml/stable-diffusion-v1-5"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu" 

HEIGHT = 512
WIDTH = 512
STEPS = 28        # Reduced for demo stability
GUIDANCE = 9.5   # Balanced

USE_API_FALLBACK = False   # Keep False for local demo

API_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"


# -----------------------------
# LOAD LOCAL MODEL (CACHE)
# -----------------------------

@st.cache_resource
def load_local_model():
    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
        safety_checker=None
    )

    pipe = pipe.to(DEVICE)
    pipe.enable_attention_slicing()
    pipe.vae.enable_slicing()

    return pipe


# -----------------------------
# INDUSTRY → SYMBOL MAPPING
# -----------------------------

def map_concept_to_symbol(user_concept):
    symbol_map = {
        "bakery": "bread loaf silhouette",
        "finance": "upward arrow symbol",
        "technology": "circuit board symbol",
        "education": "open book symbol",
        "fitness": "dumbbell icon",
        "restaurant": "fork and spoon symbol",
        "car": "side-view car silhouette",
        "drone": "quad-copter silhouette",
        "leaf": "simple leaf silhouette",
        "lion": "lion head silhouette",
        "fish": "simple fish silhouette",
        "mountain": "mountain peak silhouette"
    }

    if not user_concept:
        return "abstract geometric shape"

    return symbol_map.get(user_concept.lower(), user_concept)


# -----------------------------
# -----------------------------
# PROMPT BUILDER
# -----------------------------

def build_prompts(data):

    industry = data.get("industry", "")
    style = data.get("style", "Minimal")

    base_symbol = map_concept_to_symbol(industry)

    positive_prompt = f"""
    minimal geometric silhouette of a {base_symbol},
    bold clean vector logo,
    flat 2D design,
    pure white background,
    high contrast black and white,
    single centered object,
    modern {style.lower()} branding,
    logo mark only,
    no frame,
    no border,
    no badge,
    no icon set
    """

    negative_prompt = """
    multiple objects, grid layout, icon pack,
    textured background, patterned background,
    halftone, fabric texture, grunge,
    photo, realistic, 3D render,
    shadow, gradient, watermark,
    text, letters, typography,
    cluttered composition
    """

    return positive_prompt.strip(), negative_prompt.strip()
# LOCAL GENERATION
# -----------------------------

def generate_local(data):

    pipe = load_local_model()

    positive_prompt, negative_prompt = build_prompts(data)

    generator = torch.manual_seed(42)

    image = pipe(
        positive_prompt,
        negative_prompt=negative_prompt,
        height=HEIGHT,
        width=WIDTH,
        num_inference_steps=STEPS,
        guidance_scale=GUIDANCE,
        generator=generator
    ).images[0]

    return image


# -----------------------------
# OPTIONAL API FALLBACK
# -----------------------------

def generate_via_api(prompt):

    headers = {
        "Authorization": f"Bearer {st.secrets['STABILITY_API_KEY']}",
        "Accept": "image/*"
    }

    files = {
        "prompt": (None, prompt),
        "output_format": (None, "png")
    }

    response = requests.post(API_URL, headers=headers, files=files, timeout=60)

    if response.status_code != 200:
        return None

    return Image.open(BytesIO(response.content))


# -----------------------------
# MAIN ENTRY FUNCTION
# -----------------------------

def generate_logo(data):

    try:
        return generate_local(data)

    except Exception as e:
        print("Local generation failed:", e)

        if USE_API_FALLBACK:
            positive_prompt, _ = build_prompts(data)
            return generate_via_api(positive_prompt)

        return None




    


