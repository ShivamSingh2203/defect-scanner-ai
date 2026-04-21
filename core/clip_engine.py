import torch
import clip
from PIL import Image
import os

# ── 1. Load CLIP model ──────────────────────────────────────────────
device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)
print(f"✅ CLIP loaded on {device}")

# ── 2. Define defect prompts ────────────────────────────────────────
DEFECT_PROMPTS = [
    "a photo of a normal defect-free industrial surface",
    "a photo of a surface with a crack",
    "a photo of a surface with rust",
    "a photo of a surface with a scratch",
    "a photo of a surface with a hole",
    "a photo of a surface with contamination",
    "a photo of a broken or damaged part",
    "a photo of a misaligned industrial component",
]

# ── 3. Core detection function ──────────────────────────────────────
def detect_defect(image_path: str):
    image = preprocess(Image.open(image_path).convert("RGB")).unsqueeze(0).to(device)
    text_tokens = clip.tokenize(DEFECT_PROMPTS).to(device)

    with torch.no_grad():
        image_features = model.encode_image(image)
        text_features  = model.encode_text(text_tokens)

        image_features /= image_features.norm(dim=-1, keepdim=True)
        text_features  /= text_features.norm(dim=-1, keepdim=True)
        similarity      = (100.0 * image_features @ text_features.T).softmax(dim=-1)

    scores = similarity[0].cpu().numpy()
    results = {prompt: float(score) for prompt, score in zip(DEFECT_PROMPTS, scores)}
    return results

# ── 4. Test ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    test_image = r"D:\PROJECTS\DEFCT_SCANNER\data\mvtec\mvtec_anomaly_detection\bottle\test\broken_large\000.png"

    print("\n🔍 Running Zero-Shot Defect Detection...\n")
    results = detect_defect(test_image)

    print("📊 Defect Scores:")
    for prompt, score in sorted(results.items(), key=lambda x: -x[1]):
        bar = "█" * int(score * 50)
        print(f"{score:.4f} {bar} {prompt}")