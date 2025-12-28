# GA_02: High-Fidelity Neural Image Synthesis

## 🔗 Live Application
**Deploy Link:  **[Click here to launch the Neural Image Synthesis System](https://appigyga02-l3ywn5owdotj7ryfkyzruu.streamlit.app/)**

---
---

## Project Overview
Developed as part of the **Prodigy Infotech** Generative AI internship, this system transforms natural language descriptors into high-resolution visual assets. The core objective was to bridge the gap between raw model inference and a production-ready user interface.

## Technical Architecture
* **Model Engine:** FLUX.1-schnell (Black Forest Labs)
* **API Infrastructure:** Hugging Face Router (v2025 Architecture)
* **Frontend:** Streamlit with Adaptive System Theming
* **Security:** Integrated Streamlit Secrets (TOML) for secure API handshake, preventing credential leakage in version control.

## Key Engineering Challenges Solved
1. **API Migration (410 Gone):** Successfully debugged and migrated the inference pipeline from the legacy `api-inference` gateway to the new `router.huggingface.co` architecture.
2. **Cold-Start Optimization:** Implemented a recursive retry loop to handle 503 errors, ensuring the system waits for the cloud GPU to initialize before failing.
3. **Prompt Anchoring:** Optimized the sampling parameters to ensure high adherence to complex, photorealistic descriptors.

## Tech Stack
* **Language:** Python 3.10+
* **Libraries:** PIL (Pillow), Requests, Streamlit
* **Model Type:** Latent Diffusion Model (LDM)

---
**Internship:** Prodigy Infotech | **Track:** Generative AI | **Task:** 02