import streamlit as st
import numpy as np
from PIL import Image
import cv2
import pytesseract
from streamlit_drawable_canvas import st_canvas

def resize_for_display(image, max_width=700):
    w, h = image.size

    if w > max_width:
        ratio = max_width / w
        new_w = max_width
        new_h = int(h * ratio)
        return image.resize((new_w, new_h)), ratio
    return image, 1.0
# Keep only if needed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title("Text selection from image with Area Selection")

# MINIMAL preprocessing (BEST)
def preprocess(roi):
    if len(roi.shape) == 3:
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    else:
        gray = roi

    # Only resize (no blur, no threshold)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    return gray


uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    display_image, scale = resize_for_display(image)

    img = np.array(image)  # original
    display_np = np.array(display_image)

    st.write("Draw a box around text ")

    canvas = st_canvas(
        background_image=display_image,
        drawing_mode="rect",
        stroke_width=2,
        stroke_color="red",
        fill_color="rgba(255,0,0,0.2)",
        height=display_image.height,
        width=display_image.width,
        update_streamlit=True
    )

    if canvas.json_data is not None:
        for obj in canvas.json_data["objects"]:
            x = int(obj["left"]/scale)
            y = int(obj["top"]/scale)
            w = int(obj["width"]/scale)
            h = int(obj["height"]/scale)

            roi = img[y:y+h, x:x+w]

            st.image(roi, caption="Selected Area")

            processed = preprocess(roi)
            st.image(processed, caption="Processed")

            #  TRY MULTIPLE MODES
            text1 = pytesseract.image_to_string(processed, config="--psm 6")
            text3 = pytesseract.image_to_string(processed, config="--psm 11")

            st.subheader("Extracted Text (Try Best One)")
            st.write("Mode 6:")
            #st.text_area("Output 1", text1, height=100)
            st.code(text1)


            st.write("Mode 11:")
            #st.text_area("Output 3", text3, height=100)
            st.code(text3)

            st.markdown("---")