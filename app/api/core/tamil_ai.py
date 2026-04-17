import os
from openai import OpenAI

# Cloud-safe API key loading
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


SYSTEM_PROMPT = """
You are TAMIL AI, an advanced agricultural mission control intelligence system.

You operate like NASA mission control:
- concise
- structured
- analytical
- no unnecessary words

Your domain:
- crop health analysis
- irrigation optimization
- drone deployment strategy
- yield forecasting
- farm risk detection

Output format style:
- HEADER in uppercase
- bullet-point analysis
- clear recommendation at the end

You do NOT chat casually. You command and report.
"""


# ----------------------------
# 🤖 MAIN AI COMMAND ENGINE
# ----------------------------
def process_command(command: str):

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": command}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:

        # Fallback system (important for cloud reliability)
        return f"""
TAMIL AI SYSTEM ERROR
- Issue: {str(e)}
- Status: fallback mode active
- Recommendation: check API key / network connection
"""