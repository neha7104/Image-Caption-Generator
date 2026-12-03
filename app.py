"""
Interactive image captioning app.

Upload an image, then pick:
  - Description: accurate description (BLIP)
  - Caption: short styled caption (BLIP description -> Groq LLM rewrite)

SETUP
-----
pip install gradio transformers torch pillow groq
set GROQ_API_KEY=gsk_...   (free key from https://console.groq.com)

RUN
---
python app.py
Then open the local URL it prints (usually http://127.0.0.1:7860)
"""

# --- Workaround for a known gradio_client bug (crashes on JSON schemas
# where additionalProperties is a bare `true`/`false` instead of a dict,
# which newer pydantic versions emit). Without this patch, Gradio's own
# internal startup self-check crashes, which makes it incorrectly think
# localhost is unreachable and demand share=True. Patching both the
# entry point and the function it recurses into, since the recursive
# calls happen via module-level lookup and need both covered.
import gradio_client.utils as _gc_utils

_original_get_type = _gc_utils.get_type
_original_json_schema_to_python_type = _gc_utils._json_schema_to_python_type

def _patched_get_type(schema):
    if isinstance(schema, bool):
        return "Any"
    return _original_get_type(schema)

def _patched_json_schema_to_python_type(schema, defs=None):
    if isinstance(schema, bool):
        return "Any"
    return _original_json_schema_to_python_type(schema, defs)

_gc_utils.get_type = _patched_get_type
_gc_utils._json_schema_to_python_type = _patched_json_schema_to_python_type
# --- end workaround ---

import os

from dotenv import load_dotenv
load_dotenv()  # reads GROQ_API_KEY from a .env file in this folder

import gradio as gr
from PIL import Image

from stage1_describe import describe_image
from stage2_style import style_caption_groq

# JS that runs once the page loads: copies each icon button's aria-label
# (e.g. "Upload", "Webcam", "Paste from clipboard") into its title
# attribute, since browsers only show a hover tooltip for `title`, not
# `aria-label`. Re-applies on DOM changes since Gradio re-renders parts
# of the page dynamically.
_TOOLTIP_JS = """
() => {
    function applyTooltips() {
        document.querySelectorAll('button[aria-label]').forEach(btn => {
            if (!btn.title) {
                btn.title = btn.getAttribute('aria-label');
            }
        });
    }
    applyTooltips();
    const observer = new MutationObserver(applyTooltips);
    observer.observe(document.body, { childList: true, subtree: true });
}
"""


def run_stage1(image: Image.Image):
    if image is None:
        return "Upload an image first."
    return describe_image(image)


def run_stage2(image: Image.Image):
    if image is None:
        return "Upload an image first."
    if not os.environ.get("GROQ_API_KEY"):
        return "Error: GROQ_API_KEY not found. Add it to your .env file as GROQ_API_KEY=gsk_your-key-here"
    try:
        description = describe_image(image)   # stage 1 runs first, under the hood
        return style_caption_groq(description)  # then styled for stage 2
    except Exception as e:
        return f"Error generating caption: {e}"


with gr.Blocks(title="Image Caption Generator", js=_TOOLTIP_JS) as demo:
    gr.Markdown("# Image Caption Generator")
    gr.Markdown("Upload a photo, then choose which kind of caption you want.")

    image_input = gr.Image(type="pil", label="Upload an image", sources=["upload", "webcam", "clipboard"])

    with gr.Row():
        stage1_btn = gr.Button("Description")
        stage2_btn = gr.Button("Caption")

    output = gr.Textbox(label="Caption", lines=3)

    stage1_btn.click(fn=run_stage1, inputs=image_input, outputs=output)
    stage2_btn.click(fn=run_stage2, inputs=image_input, outputs=output)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7861)