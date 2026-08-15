import openai
import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# Initialize OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

async def generate_fashion_image(
    prompt: str,
    style: str = "photorealistic, studio lighting, white background",
    width: int = 1024,
    height: int = 1024
) -> str:
    """
    Generate a fashion image using DALL-E 3.
    Returns a URL to the generated image.
    """
    try:
        # Enrich the prompt with fashion context
        full_prompt = f"Fashion design element: {prompt}. Style: {style}. High quality, detailed, professional fashion photography."
        
        logger.info(f"Generating image with prompt: {full_prompt[:100]}...")
        
        response = openai.images.generate(
            model="dall-e-3",
            prompt=full_prompt,
            n=1,
            size="1024x1024",
            quality="standard",
        )
        
        image_url = response.data[0].url
                                        ccessfully: {ima        50                                         
                                   
                      "Image generation error: {e}")
        raise Exception(f"Failed to generate image: {str(e)}")
