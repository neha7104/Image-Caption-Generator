"""
Stage 2 - Rewrite an accurate description into a short, stylish caption.

Takes the factual output from stage1_describe.py and asks an LLM to turn it
into a short, evocative caption, the way you'd actually write for a post.

Default: Groq's free API (no credit card needed, hosted, fast).
Also included: Anthropic (Claude) and OpenAI (GPT) versions, in case you
have a key for those and prefer them instead.

SETUP (Groq - default, free)
-----------------------------
pip install groq

1. Go to https://console.groq.com
2. Sign up (no credit card required for the free tier)
3. Create an API key
4. Set it as an environment variable:
   Windows (PowerShell):  $env:GROQ_API_KEY="gsk_..."
   Windows (cmd):         set GROQ_API_KEY=gsk_...

SETUP (Claude / GPT - optional alternatives)
---------------------------------------------
pip install anthropic   # or: pip install openai
$env:ANTHROPIC_API_KEY="sk-ant-..."   # or: $env:OPENAI_API_KEY="sk-..."
"""

import os

# Groq retired llama-3.1-8b-instant (Aug 2026). Its recommended replacement
# is openai/gpt-oss-20b. If Groq retires this one too, check the current
# list at https://console.groq.com/docs/deprecations
GROQ_MODEL = "openai/gpt-oss-20b"

STYLE_PROMPT = """You are writing a short caption for a photo.
Here is an accurate, literal description of the photo: "{description}"

Write a caption for this photo the way a person would write it for a
social media post: short (under 12 words), evocative, no literal
restating of every object in the image. Optionally include 1-2 relevant
emoji. Do not include hashtags unless asked. Return ONLY the caption
text, nothing else."""


def style_caption_groq(description: str) -> str:
    """Free, hosted, fast - default option. Needs GROQ_API_KEY."""
    from groq import Groq
    client = Groq(api_key=os.environ["GROQ_API_KEY"])
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        # gpt-oss is a reasoning model: it "thinks" before answering, and
        # that thinking counts toward max_tokens. 60 was too small and could
        # return an empty caption, so the limit is raised.
        max_tokens=500,
        messages=[{"role": "user", "content": STYLE_PROMPT.format(description=description)}],
    )
    caption = (response.choices[0].message.content or "").strip()
    return caption or "The model returned an empty caption - click Caption again."


def style_caption_anthropic(description: str) -> str:
    """Paid option. Needs ANTHROPIC_API_KEY."""
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=60,
        messages=[{"role": "user", "content": STYLE_PROMPT.format(description=description)}],
    )
    return response.content[0].text.strip()


def style_caption_openai(description: str) -> str:
    """Paid option. Needs OPENAI_API_KEY."""
    from openai import OpenAI
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=60,
        messages=[{"role": "user", "content": STYLE_PROMPT.format(description=description)}],
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    import sys
    description = sys.argv[1] if len(sys.argv) > 1 else "a dog running through grass"
    print("Caption:", style_caption_groq(description))