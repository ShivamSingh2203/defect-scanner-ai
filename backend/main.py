from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import sys

# ── Import our CLIP engine ──────────────────────────────────────────
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from core.clip_engine import detect_defect

app = FastAPI(title="Zero-Shot Defect Scanner API")

# ── Allow frontend to talk to backend ──────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Temp folder for uploaded images ────────────────────────────────
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ── Health check endpoint ───────────────────────────────────────────
@app.get("/")
def root():
    return {"status": "✅ Defect Scanner API is running!"}

# ── Main defect detection endpoint ─────────────────────────────────
@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    # Save uploaded image temporarily
    temp_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run CLIP detection
    results = detect_defect(temp_path)

    # Find top defect
    top_defect = max(results, key=results.get)
    top_score  = results[top_defect]

    # Clean up temp file
    os.remove(temp_path)

    return {
        "top_defect": top_defect,
        "top_score": round(top_score, 4),
        "all_scores": results
    }