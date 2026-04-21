import streamlit as st
import requests
import matplotlib.pyplot as plt
from PIL import Image

st.set_page_config(
    page_title="DefectScan AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=Syne:wght@700;800&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #F0F2F7 !important;
    font-family: 'DM Sans', sans-serif !important;
}

#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] {
    display: none !important;
}

.block-container {
    padding: 2rem 3rem 4rem 3rem !important;
    max-width: 1400px !important;
}

[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.9) !important;
    border: 2px dashed rgba(99,102,241,0.3) !important;
    border-radius: 16px !important;
    padding: 1rem !important;
}

section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.8) !important;
}
</style>
""", unsafe_allow_html=True)

# ── HERO ────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:3rem 0 2rem 0;">
    <div style="display:inline-block;background:rgba(99,102,241,0.08);border:1px solid rgba(99,102,241,0.25);border-radius:50px;padding:6px 20px;margin-bottom:1.5rem;">
        <span style="font-size:0.72rem;font-weight:700;color:#6366F1;letter-spacing:0.12em;text-transform:uppercase;font-family:sans-serif;">
            ● Zero-Shot Vision AI &nbsp;·&nbsp; No Training Required
        </span>
    </div>
    <div style="font-family:sans-serif;font-size:3.5rem;font-weight:800;line-height:1.05;letter-spacing:-0.03em;background:linear-gradient(135deg,#1a1a2e 0%,#6366F1 55%,#0EA5E9 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin-bottom:1rem;">
        DefectScan AI
    </div>
    <div style="font-family:sans-serif;font-size:1.05rem;color:#64748B;max-width:480px;margin:0 auto 2rem auto;line-height:1.7;">
        Industrial defect detection powered by OpenAI CLIP. Upload any part image and get instant AI analysis.
    </div>
    <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;">
        <span style="background:white;border:1px solid #E2E8F0;border-radius:8px;padding:5px 14px;font-size:0.76rem;color:#475569;font-family:sans-serif;font-weight:600;box-shadow:0 1px 4px rgba(0,0,0,0.06);">⚡ CLIP ViT-B/32</span>
        <span style="background:white;border:1px solid #E2E8F0;border-radius:8px;padding:5px 14px;font-size:0.76rem;color:#475569;font-family:sans-serif;font-weight:600;box-shadow:0 1px 4px rgba(0,0,0,0.06);">🔬 MVTec AD Dataset</span>
        <span style="background:white;border:1px solid #E2E8F0;border-radius:8px;padding:5px 14px;font-size:0.76rem;color:#475569;font-family:sans-serif;font-weight:600;box-shadow:0 1px 4px rgba(0,0,0,0.06);">🚀 FastAPI Backend</span>
        <span style="background:white;border:1px solid #E2E8F0;border-radius:8px;padding:5px 14px;font-size:0.76rem;color:#475569;font-family:sans-serif;font-weight:600;box-shadow:0 1px 4px rgba(0,0,0,0.06);">🎯 8 Defect Classes</span>
    </div>
</div>
<div style="height:1px;background:linear-gradient(90deg,transparent,rgba(99,102,241,0.2),transparent);margin-bottom:2.5rem;"></div>
""", unsafe_allow_html=True)

# ── COLUMNS ─────────────────────────────────────────────────────────
col1, gap, col2 = st.columns([1, 0.05, 1.1])

with col1:
    st.markdown("""
    <div style="background:white;border-radius:24px;padding:1.5rem;box-shadow:0 4px 24px rgba(0,0,0,0.07);border:1px solid #F1F5F9;margin-bottom:1rem;">
        <div style="display:flex;align-items:center;gap:10px;">
            <div style="width:38px;height:38px;background:linear-gradient(135deg,#6366F1,#8B5CF6);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1.1rem;">📤</div>
            <div>
                <div style="font-family:sans-serif;font-size:1.05rem;font-weight:700;color:#1a1a2e;">Upload Image</div>
                <div style="font-size:0.74rem;color:#94A3B8;font-family:sans-serif;">PNG · JPG · JPEG · BMP</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("", type=["png", "jpg", "jpeg", "bmp"], label_visibility="collapsed")

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.markdown("""
        <div style="background:white;border-radius:20px;padding:1.2rem;box-shadow:0 4px 20px rgba(0,0,0,0.06);border:1px solid #F1F5F9;margin-top:1rem;">
        <div style="font-size:0.7rem;color:#94A3B8;font-family:sans-serif;margin-bottom:0.8rem;text-transform:uppercase;letter-spacing:0.1em;font-weight:600;">Preview</div>
        """, unsafe_allow_html=True)
        st.image(image, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(f"""
        <div style="background:rgba(99,102,241,0.05);border:1px solid rgba(99,102,241,0.15);border-radius:12px;padding:0.9rem 1.2rem;margin-top:1rem;display:flex;align-items:center;gap:10px;">
            <span style="font-size:1.2rem;">📄</span>
            <div>
                <div style="font-size:0.82rem;font-weight:600;color:#1a1a2e;font-family:sans-serif;">{uploaded_file.name}</div>
                <div style="font-size:0.73rem;color:#94A3B8;font-family:sans-serif;">{image.size[0]} x {image.size[1]} px &nbsp;·&nbsp; {uploaded_file.size // 1024} KB</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

with col2:
    if uploaded_file is None:
        st.markdown("""
        <div style="background:white;border-radius:24px;padding:3.5rem 2rem;box-shadow:0 4px 24px rgba(0,0,0,0.07);border:1px solid #F1F5F9;text-align:center;">
            <div style="width:72px;height:72px;background:linear-gradient(135deg,rgba(99,102,241,0.1),rgba(14,165,233,0.1));border:1px solid rgba(99,102,241,0.15);border-radius:20px;display:flex;align-items:center;justify-content:center;font-size:1.8rem;margin:0 auto 1rem auto;">🔬</div>
            <div style="font-family:sans-serif;font-size:1.25rem;font-weight:700;color:#1a1a2e;margin-bottom:0.6rem;">Awaiting Sample</div>
            <div style="font-family:sans-serif;font-size:0.85rem;color:#94A3B8;max-width:250px;margin:0 auto 1.5rem auto;line-height:1.7;">Upload an industrial part image to begin AI-powered defect analysis</div>
            <div style="display:flex;flex-direction:column;gap:8px;max-width:230px;margin:0 auto;">
                <div style="background:rgba(99,102,241,0.05);border:1px solid rgba(99,102,241,0.12);border-radius:10px;padding:8px 14px;font-size:0.78rem;color:#6366F1;font-family:sans-serif;font-weight:500;text-align:left;">✓  Crack detection</div>
                <div style="background:rgba(99,102,241,0.05);border:1px solid rgba(99,102,241,0.12);border-radius:10px;padding:8px 14px;font-size:0.78rem;color:#6366F1;font-family:sans-serif;font-weight:500;text-align:left;">✓  Rust and corrosion</div>
                <div style="background:rgba(99,102,241,0.05);border:1px solid rgba(99,102,241,0.12);border-radius:10px;padding:8px 14px;font-size:0.78rem;color:#6366F1;font-family:sans-serif;font-weight:500;text-align:left;">✓  Surface scratches</div>
                <div style="background:rgba(99,102,241,0.05);border:1px solid rgba(99,102,241,0.12);border-radius:10px;padding:8px 14px;font-size:0.78rem;color:#6366F1;font-family:sans-serif;font-weight:500;text-align:left;">✓  Misalignment and holes</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        with st.spinner("🧠 Running CLIP inference..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "image/png")}
            try:
                response = requests.post("http://127.0.0.1:8000/detect", files=files)
                data = response.json()

                top_defect = data["top_defect"]
                top_score  = data["top_score"]
                all_scores = data["all_scores"]
                pct = top_score * 100

                if top_score > 0.5:
                    bb = "rgba(239,68,68,0.07)"; bc = "rgba(239,68,68,0.2)"; fc = "#EF4444"; bt = "DEFECT DETECTED"
                elif top_score > 0.3:
                    bb = "rgba(245,158,11,0.07)"; bc = "rgba(245,158,11,0.2)"; fc = "#F59E0B"; bt = "POSSIBLE DEFECT"
                else:
                    bb = "rgba(16,185,129,0.07)"; bc = "rgba(16,185,129,0.2)"; fc = "#10B981"; bt = "SURFACE NORMAL"

                short = top_defect.replace("a photo of a ","").replace("surface with a ","").replace("surface with ","").replace("industrial ","").capitalize()

                st.markdown(f"""
                <div style="background:white;border-radius:24px;padding:2rem;box-shadow:0 4px 24px rgba(0,0,0,0.07);border:1px solid #F1F5F9;margin-bottom:1.2rem;">
                    <div style="display:inline-flex;align-items:center;gap:8px;background:{bb};border:1px solid {bc};border-radius:50px;padding:6px 16px;margin-bottom:1.8rem;">
                        <span style="width:7px;height:7px;background:{fc};border-radius:50%;display:inline-block;"></span>
                        <span style="font-size:0.73rem;font-weight:700;color:{fc};font-family:sans-serif;letter-spacing:0.09em;">{bt}</span>
                    </div>
                    <div style="display:flex;align-items:flex-end;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin-bottom:1.8rem;">
                        <div>
                            <div style="font-size:0.7rem;color:#94A3B8;font-family:sans-serif;text-transform:uppercase;letter-spacing:0.1em;font-weight:600;margin-bottom:0.4rem;">Top Match</div>
                            <div style="font-family:sans-serif;font-size:1.35rem;font-weight:700;color:#1a1a2e;">{short}</div>
                        </div>
                        <div style="text-align:right;">
                            <div style="font-size:0.7rem;color:#94A3B8;font-family:sans-serif;text-transform:uppercase;letter-spacing:0.1em;font-weight:600;margin-bottom:0.3rem;">Confidence</div>
                            <div style="font-family:sans-serif;font-size:2.8rem;font-weight:800;color:#6366F1;line-height:1;letter-spacing:-0.02em;">{pct:.1f}<span style="font-size:1.1rem;color:#CBD5E1;">%</span></div>
                        </div>
                    </div>
                    <div style="height:8px;background:#F1F5F9;border-radius:4px;overflow:hidden;">
                        <div style="height:100%;width:{pct}%;background:linear-gradient(90deg,#6366F1,#0EA5E9);border-radius:4px;"></div>
                    </div>
                    <div style="display:flex;justify-content:space-between;margin-top:0.4rem;">
                        <span style="font-size:0.68rem;color:#CBD5E1;font-family:sans-serif;">0%</span>
                        <span style="font-size:0.68rem;color:#CBD5E1;font-family:sans-serif;">100%</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("""
                <div style="background:white;border-radius:24px;padding:1.8rem 2rem 1rem 2rem;box-shadow:0 4px 24px rgba(0,0,0,0.07);border:1px solid #F1F5F9;">
                <div style="font-family:sans-serif;font-size:1rem;font-weight:700;color:#1a1a2e;margin-bottom:1rem;">All Defect Scores</div>
                """, unsafe_allow_html=True)

                labels = [p.replace("a photo of a ","").replace("surface with a ","").replace("surface with ","").replace("industrial ","").capitalize() for p in all_scores.keys()]
                values = list(all_scores.values())
                max_v  = max(values)
                colors = ['#6366F1' if v == max_v else '#E2E8F0' for v in values]

                fig, ax = plt.subplots(figsize=(6.5, 3.8))
                fig.patch.set_facecolor('none')
                ax.set_facecolor('none')
                bars = ax.barh(labels, values, color=colors, height=0.52, zorder=3)
                for bar, val in zip(bars, values):
                    tc = '#1a1a2e' if val == max_v else '#94A3B8'
                    ax.text(bar.get_width() + 0.008, bar.get_y() + bar.get_height()/2,
                            f'{val:.3f}', va='center', fontsize=8.5,
                            color=tc, fontweight='600', fontfamily='monospace')
                ax.set_xlim(0, 1.15)
                ax.invert_yaxis()
                ax.tick_params(axis='y', labelsize=8.5, colors='#475569', pad=5)
                ax.tick_params(axis='x', labelsize=7.5, colors='#CBD5E1')
                for spine in ['top','right','left']:
                    ax.spines[spine].set_visible(False)
                ax.spines['bottom'].set_color('#F1F5F9')
                ax.xaxis.grid(True, color='#F1F5F9', linewidth=0.8, zorder=0)
                ax.set_axisbelow(True)
                plt.tight_layout(pad=0.4)
                st.pyplot(fig, transparent=True)
                st.markdown("</div>", unsafe_allow_html=True)

            except Exception as e:
                st.markdown(f"""
                <div style="background:rgba(239,68,68,0.05);border:1px solid rgba(239,68,68,0.15);border-radius:20px;padding:2rem;text-align:center;">
                    <div style="font-size:2rem;margin-bottom:1rem;">⚠️</div>
                    <div style="font-family:sans-serif;font-size:1rem;font-weight:700;color:#EF4444;margin-bottom:0.6rem;">Backend Unreachable</div>
                    <div style="font-family:sans-serif;font-size:0.82rem;color:#94A3B8;line-height:1.7;">
                        Make sure FastAPI is running in another terminal:<br><br>
                        uvicorn backend.main:app --reload
                    </div>
                </div>
                """, unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-top:4rem;padding-top:2rem;border-top:1px solid #F1F5F9;text-align:center;">
    <div style="font-family:sans-serif;font-size:0.72rem;color:#CBD5E1;margin-bottom:0.8rem;letter-spacing:0.1em;text-transform:uppercase;">Built With</div>
    <div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;">
        <span style="background:rgba(99,102,241,0.07);border:1px solid rgba(99,102,241,0.15);border-radius:8px;padding:5px 14px;font-size:0.74rem;color:#6366F1;font-family:sans-serif;font-weight:600;">OpenAI CLIP</span>
        <span style="background:rgba(14,165,233,0.07);border:1px solid rgba(14,165,233,0.15);border-radius:8px;padding:5px 14px;font-size:0.74rem;color:#0EA5E9;font-family:sans-serif;font-weight:600;">FastAPI</span>
        <span style="background:rgba(239,68,68,0.07);border:1px solid rgba(239,68,68,0.15);border-radius:8px;padding:5px 14px;font-size:0.74rem;color:#EF4444;font-family:sans-serif;font-weight:600;">Streamlit</span>
        <span style="background:rgba(16,185,129,0.07);border:1px solid rgba(16,185,129,0.15);border-radius:8px;padding:5px 14px;font-size:0.74rem;color:#10B981;font-family:sans-serif;font-weight:600;">MVTec AD</span>
        <span style="background:rgba(245,158,11,0.07);border:1px solid rgba(245,158,11,0.15);border-radius:8px;padding:5px 14px;font-size:0.74rem;color:#F59E0B;font-family:sans-serif;font-weight:600;">PyTorch</span>
    </div>
    <div style="font-family:sans-serif;font-size:0.7rem;color:#E2E8F0;margin-top:1.2rem;">
        Zero-Shot Industrial Defect Scanner · Powered by Vision-Language Models
    </div>
</div>
""", unsafe_allow_html=True)
