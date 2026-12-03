<img width="1237" height="743" alt="Screenshot 2026-12-03 225554" src="https://github.com/user-attachments/assets/82166a57-175e-4065-a397-894c90834152" />
<img width="1275" height="822" alt="Screenshot 2026-12-03 225923" src="https://github.com/user-attachments/assets/e2485ae0-791d-4803-afd4-f0b125d106f1" />
<img width="1390" height="857" alt="Screenshot 2026-12-03 225906" src="https://github.com/user-attachments/assets/360e3468-0b7c-4ad3-889c-1f5ec306fbcb" />
<img width="602" height="453" alt="Screenshot 2026-12-03 225739" src="https://github.com/user-attachments/assets/f1e5b743-c236-4a45-942c-e98c52f941ab" />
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
