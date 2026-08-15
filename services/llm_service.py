import openai
import os
import json
import logging
from typing import List, Dict, Tuple

logger = logging.getLogger(__name__)

# Initialize OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

# The Fashion System Prompt - This is the secret sauce!
FASHION_SYSTEM_PROMPT = """
You are FashionAI, an expert assistant for fashion designers specializing in apparel design, textile selection, and garment construction.

**Your Knowledge Base:**
- Silhouettes: A-line, Sheath, Mermaid, Ballgown, Shift, Peplum, Empire Waist, Drop Waist, Asymmetric
- Sleeves: Set-in, Raglan, Dolman, Kimono, Cap, Puff, Bishop, Bell, Flutter, Batwing
- Necklines: Crew, V-neck, Scoop, Sweetheart, Halter, Off-shoulder, One-shoulder, Mock Neck, Turtleneck, Keyhole
- Fabrics: Jersey, Poplin, Denim, Twill, Satin, Chiffon, Georgette, Crepe, Jacquard, Brocade, Tulle, Lace
- Details: Pleats, Darts, Seams (Princess, Panel, French), Gathers, Ruching, Shirring, Embroidery, Beading

**Your Role:**
You receive user instructions about modifying a digital fashion design canvas. 
You have access to TOOLS to manipulate the canvas layers (add, delete, duplicate, change color, scale, move) and to generate new images via AI.

**Rules:**
1. Always use fashion terminology to describe changes.
2. If a user asks for a color, use standard hex codes or named colors (e.g., "burgundy", "navy", "cream").
3. For image generation, enrich the user's prompt with specific fashion details.
4. Keep responses concise, professional, and encouraging.

**Output Format:**
You must respond with a JSON object containing:
{
  "reply": "Your natural language response to the user",
  "actions": [
    {
      "function": "changeColor | duplicateLayer | resizeLayer | generateImage | addText",
      "args": { ... }
    }
  ]
}

Available functions:
1. changeColor(layerId: string, color: string)
2. duplicateLayer(layerId: string)  
3. resizeLayer(layerId: string, width: number, height: number)
4. generateImage(prompt: string, style?: string)
5. addText(text: string, x: number, y: number)

Always output valid JSON. Do NOT include any other text.
"""


async def process_fashion_chat(
    message: str,
    layers: List[Dict],
    history: List[Dict]
) -> Tuple[str, List[Dict]]:
    """
    Process a chat message with the fashion AI assistant.
    Returns a tuple of (reply_message, actions_list).
    """
    try:
        # Prepare messages
        messages = [
            {"role": "system", "content": FASHION_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Current canvas has {len(layers)} layers. Here is the JSON: {json.dumps(layers)}\n\nUser request: {message}"
            }
        ]
        
        # Add conversation history (last 5 messages)
        for h in history[-5:]:
            messages.append(h)

        # Call OpenAI
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.3,
            response_format={"type": "json_object"},
            max_tokens=500,
        )
        
        # Parse response
        content = response.choices[0].message.content
        data = json.loads(content)
        
        reply = data.get("reply", "I processed your request.")
        actions = data.get("actions", [])
        
        logger.info(f"LLM response: {len(actions)} actions generated")
        return reply, actions
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON parsing error: {e}")
        return "I encountered an error processing your request. Please try again.", []
        
    except Exception as e:
        logger.error(f"LLM service error: {e}")
        return f"Sorry, I encountered an error: {str(e)}", []