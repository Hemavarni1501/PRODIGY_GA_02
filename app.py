import streamlit as st
import requests
import io
from PIL import Image

# 1. System UI Configuration
st.set_page_config(page_title="Neural Image Synthesis | GA_02", layout="wide")

# Professional System Styling
st.markdown("""
    <style>
    .stApp { background-color: transparent; }
    .stButton > button { 
        width: 100%; font-weight: 600; height: 3em; 
        border-radius: 4px; border: 1px solid #ccc;
    }
    .img-frame {
        border: 1px solid rgba(150, 150, 150, 0.2);
        padding: 10px;
        border-radius: 10px;
        background-color: rgba(150, 150, 150, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Engine Logic
API_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
# REPLACE THE STRING BELOW CAREFULLY
RAW_TOKEN = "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" 
HEADERS = {"Authorization": f"Bearer {RAW_TOKEN.strip()}"}

def generate_image(prompt_text):
    import time
    for i in range(5): 
        try:
            payload = {"inputs": prompt_text}
            response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=100)
            
            if response.status_code == 200:
                return response.content
            elif response.status_code == 503:
                st.warning(f"Engine is warming up. Please wait... (Attempt {i+1}/5)")
                time.sleep(20) 
            elif response.status_code == 401:
                # This specifically catches the token issue
                st.error(f"Auth Failed (401). Verify token starts with hf_ and has no spaces.")
                return None
            else:
                st.error(f"Engine Error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            st.error(f"Connection Error: {e}")
            return None
    return None

# 3. User Interface
st.title("Neural Image Synthesis System")
st.caption("PRODIGY INFOTECH | TRACK: GA | TASK: 02")
st.markdown("---")

# Layout
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("Synthesis Parameters")
    prompt = st.text_area("Latent Space Descriptor", 
                          placeholder="e.g. A futuristic city with neon lights, photorealistic, 8k...",
                          height=150)
    
    run_btn = st.button("EXECUTE SYNTHESIS")

with col2:
    st.subheader("Generated Asset")
    if run_btn and prompt:
        with st.spinner("Denoising latent variables..."):
            image_data = generate_image(prompt)
            if image_data:
                # Convert raw bytes to a visible image
                img = Image.open(io.BytesIO(image_data))
                st.markdown('<div class="img-frame">', unsafe_allow_html=True)
                st.image(img, use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Download button for the final asset
                st.download_button("Export PNG", image_data, "synthesis_output.png", "image/png")
            else:
                st.error("System Error: The engine is currently busy or token is invalid.")
    else:
        st.info("Awaiting descriptor input.")