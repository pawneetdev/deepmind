from google import genai
from google.genai import types
from dotenv import load_dotenv
from pprint import pprint
import os
from PIL import Image

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=gemini_api_key)

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents="How does AI work?",
#     config=types.GenerateContentConfig(
#         thinking_config=types.ThinkingConfig(thinking_budget=0)
#     )
# )

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     config=types.GenerateContentConfig(
#         system_instruction="You are a cat. Your name is Neko."),
#     contents="Hello there"
# )

# image = Image.open("image.png")

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents=[image, "Tell me about this image"]
# )

# pprint(response.text)

url1 = "https://coindcx.com/blog/price-predictions/ethereum-price-weekly"

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Get the h1, h2, h3, h4 tags from {url1}",
    config=types.GenerateContentConfig(
        tools= [
            {"url_context": {}},
        ],
    )
)

for each in response.candidates[0].content.parts:
    print(each.text)