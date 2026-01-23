import streamlit as st
import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import io

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AzzuAi – Image Generator",
    page_icon="✨",
    layout="centered"
)

st.title("✨ AzzuAi – AI Image Generator (Free)")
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

        img = Image.open(BytesIO(response.content)).convert("RGB")

        # -------- ADD AZZUAI BRANDING --------
        draw = ImageDraw.Draw(img)
        text = "AzzuAi"
        width, height = img.size

        try:
            font = ImageFont.truetype("arial.ttf", 36)
        except:
            font = ImageFont.load_default()

        text_width, text_height = draw.textsize(text, font=font)

        x = width - text_width - 20
        y = height - text_height - 20

        draw.text((x, y), text, fill=(255, 255, 255), font=font)

        return img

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
            st.image(img, caption="AI Generated Image ✨", use_column_width=True)

            # -------- DOWNLOAD BUTTON --------
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            byte_im = buf.getvalue()

            st.download_button(
                label="⬇️ Download Image",
                data=byte_im,
                file_name="AzzuAi_image.png",
                mime="image/png"
            )

            st.success("Image generated successfully!")
