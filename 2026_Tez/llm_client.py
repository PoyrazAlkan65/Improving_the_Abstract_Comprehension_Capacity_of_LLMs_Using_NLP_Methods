import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("VERCEL_AI_API_KEY"),
    base_url=os.getenv("VERCEL_AI_BASE_URL"),
)

MODEL = os.getenv("VERCEL_AI_MODEL")


def generate_response(prompt: str, system_prompt: str = None) -> str:
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    reply = generate_response("Merhaba, bir test mesajı.")
    print(reply)
