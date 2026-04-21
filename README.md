# Zero-Shot Industrial Defect Scanner

## How To Run

### Step 1 - Install Dependencies
```
pip install torch torchvision
pip install pillow numpy matplotlib opencv-python
pip install git+https://github.com/openai/CLIP.git
pip install streamlit
pip install fastapi uvicorn python-multipart
pip install pandas scikit-learn
```

### Step 2 - Open TWO terminals

**Terminal 1 - Start Backend:**
```
uvicorn backend.main:app --reload
```

**Terminal 2 - Start Frontend:**
```
streamlit run ui\app.py
```

### Step 3 - Open Browser
```
http://localhost:8501
```

### Step 4 - Test
- Click Upload
- Pick any image from data\mvtec\mvtec_anomaly_detection\bottle\test\broken_large\
- See the defect results!

---

Built with CLIP + FastAPI + Streamlit
