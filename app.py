import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import os

# ---------------- CONFIG ----------------
API_URL = "https://image.pollinations.ai/prompt/"
APP_NAME = "✨ AzzuAi – AI Image Generator (Free)"

# ---------------- UI ----------------
st.set_page_config(page_title="AzzuAi", layout="centered")
st.title(APP_NAME)

prompt = st.text_input(
    "Describe image (e.g. realistic sunset, cinematic lighting)",
    placeholder="Enter your prompt"
)

# ---------------- FUNCTION ----------------
def generate_image(prompt):
    url = API_URL + prompt.replace(" ", "%20")
    response = requests.get(url, timeout=120)

    if response.status_code != 200 or not response.content:
        return None

    try:
        return Image.open(BytesIO(response.content))
    except:
        return None

# ---------------- BUTTON ----------------
if st.button("Generate AI Image"):
    if not prompt.strip():
        st.warning("⚠️ Please enter a prompt")
    else:
        with st.spinner("Generating image... please wait"):
            img = generate_image(prompt)

        if img:
            st.image(img, caption="AI Generated Image ✨", use_container_width=True)

            # 🔽 DOWNLOAD BUTTON (IMPORTANT PART)
            img_bytes = BytesIO()
            img.save(img_bytes, format="PNG")
            img_bytes.seek(0)

            st.download_button(
                label="⬇️ Download Image",
                data=img_bytes,
                file_name="AzzuAi_Image.png",
                mime="image/png"
            )

        else:
            st.error("❌ Image generation failed. Try again after 30–60 seconds.")
