
import os
import gradio as gr
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
Act like an AI Buddy.
Explain whatever is asked by the user clearly and simply.
Use examples whenever helpful.
Keep answers concise.
"""


def chat(message, history):
    conversation = ""

    for item in history:
        content = str(item["content"])

        if item["role"] == "user":
            conversation += "User: " + content + "\n"

        elif item["role"] == "assistant":
            conversation += "AI Buddy: " + content + "\n"

    conversation += "User: " + str(message) + "\n"
    conversation += "AI Buddy:"

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.4,
            max_output_tokens=300,
        )
    )

    return response.text


app = gr.ChatInterface(
    fn=chat,
    title="Study Buddy",
    description="Ask me anything.",
)

app.launch()