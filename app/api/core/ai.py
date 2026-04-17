from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def run_ai(command):
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are TAMIL AI agricultural command core."},
            {"role": "user", "content": command}
        ]
    )
    return res.choices[0].message.content