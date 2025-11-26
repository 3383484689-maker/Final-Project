import streamlit as st
from PIL import Image, ImageFilter
import io

st.set_page_config(page_title="AI Cartoon Transformer", page_icon="🎨")

st.title("AI Cartoon Transformer")
st.write("Upload a photo and get a cartoon-styled version!")

uploaded_file = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Original Image", use_column_width=True)

    st.write("Generating cartoon style...")

    # 模拟卡通效果
    cartoon_image = image.convert("RGB").filter(ImageFilter.EDGE_ENHANCE_MORE)

    st.image(cartoon_image, caption="Cartoon Style Image", use_column_width=True)

    # 提供下载
    buf = io.BytesIO()
    cartoon_image.save(buf, format="PNG")
    byte_im = buf.getvalue()
    st.download_button(
        label="Download Cartoon Image",
        data=byte_im,
        file_name="cartoon_image.png",
        mime="image/png"
    )
