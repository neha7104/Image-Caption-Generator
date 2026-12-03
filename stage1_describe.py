"""
Stage 1 — Accurate captioning with a pretrained model (BLIP).

Replaces the from-scratch VGG16+LSTM model with Salesforce's BLIP, which is
already trained on ~14M+ image-caption pairs. No training required — this
gives you accurate, general-purpose captions out of the box.

SETUP
-----
pip install transformers torch pillow

First run will download the model weights (~990MB) from Hugging Face and
cache them locally — needs an internet connection once.
"""

from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

MODEL_NAME = "Salesforce/blip-image-captioning-base"

print("Loading BLIP (first run downloads weights, ~990MB)...")
processor = BlipProcessor.from_pretrained(MODEL_NAME)
model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)
print("Ready.")


def describe_image(image: Image.Image) -> str:
    """Return an accurate factual description of the image."""
    inputs = processor(image, return_tensors="pt")
    out = model.generate(**inputs, max_new_tokens=40)
    return processor.decode(out[0], skip_special_tokens=True)


if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "test.jpg"
    img = Image.open(path)
    print("Description:", describe_image(img))
