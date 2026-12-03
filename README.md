# Image Caption Generator

Upload a photo, then get either an accurate description or a short styled caption.

## Get your free API key (Groq)

1. Go to https://console.groq.com
2. Sign up (no credit card required)
3. Create an API key (starts with `gsk_...`)

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Set your API key

```powershell
$env:GROQ_API_KEY="gsk_your-key-here"
```

(Only lasts for the current terminal session — re-set it each time you open a new terminal, or add it to your system environment variables to persist.)

## Run

```powershell
python app.py
```

First run downloads BLIP's weights (~990MB, one-time, needs internet). It'll print a local URL, e.g. `http://127.0.0.1:7860` — open that in your browser.

## Use it

1. Upload any photo
2. Click **Description** → accurate factual caption
3. Click **Caption** → short, stylized caption

## Files

| File | Purpose |
|---|---|
| `stage1_describe.py` | Accurate captioning using pretrained BLIP |
| `stage2_style.py` | Rewrites the description into a short styled caption via Groq (free) — Claude/GPT versions also included if you'd rather use those |
| `app.py` | The Gradio web app tying both together |
| `requirements.txt` | Dependencies |
