import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import io

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Image Generator (Real AI)",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Image Generator (Real AI – Free)")
st.write("Describe image (e.g. realistic sunset, cinematic lighting)")

# ---------------- INPUT ----------------
prompt = st.text_input("Enter your prompt")

# ---------------- FUNCTION ----------------
def generate_image(prompt):
    try:
        short_prompt = prompt.split(",")[0]
        url = f"https://image.pollinations.ai/prompt/{short_prompt}"
        response = requests.get(url, timeout=60)

        if response.status_code != 200 or not response.content:
            return None

        return Image.open(BytesIO(response.content))

    except Exception:
        return None

# ---------------- BUTTON ----------------
if st.button("Generate AI Image"):
    if not prompt.strip():
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Generating image... please wait ⏳"):
            img = generate_image(prompt)

        if img is None:
            st.error(
                "AI model is loading or returned empty response.\n"
                "Please wait 30–60 seconds and try again."
            )
        else:
            st.image(img, caption="AI Generated Image 🎨", use_column_width=True)

            # -------- DOWNLOAD BUTTON --------
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            byte_im = buf.getvalue()

            st.download_button(
                label="⬇️ Download Image",
                data=byte_im,
                file_name="ai_generated_image.png",
                mime="image/png"
            )

            st.success("Image generated successfully!")
