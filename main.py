import streamlit as st
from PIL import Image
import torch
from torchvision.utils import save_image

st.set_page_config(page_title="EPI10 - AI Image Generator", page_icon="🎨", layout="centered")

st.title("🎨 EPI10 - AI Image Generator (Offline)")
st.markdown("Enter a prompt and generate an AI image — no API required!")

prompt = st.text_input("Enter your prompt:")

if st.button("Generate Image"):
    # Dummy AI image (replace with real model later)
    image = torch.rand(3, 64, 64)
    save_image(image, "output.png")
    
    img = Image.open("output.png").resize((256, 256))
    st.image(img, caption=f"Generated for: {prompt}", use_column_width=True)

    with open("output.png", "rb") as file:
        st.download_button("💾 Download Image", data=file, file_name="generated_image.png", mime="image/png")
