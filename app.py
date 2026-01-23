import streamlit as st
import requests
from PIL import Image
from io import BytesIO

st.title("🤖 AI Image Generator (Real AI – Free)")

prompt = st.text_input("Describe image (e.g. realistic sunset, cinematic lighting)")

def generate_image(prompt):
    url = f"https://image.pollinations.ai/prompt/{prompt}"
    response = requests.get(url)
    return Image.open(BytesIO(response.content))

if st.button("Generate AI Image"):
    if prompt:
        with st.spinner("AI image generate ho rahi hai..."):
            img = generate_image(prompt)
            st.image(img, caption="AI Generated Image 🤖🎨")
    else:
        st.warning("Please image description likhiye")
